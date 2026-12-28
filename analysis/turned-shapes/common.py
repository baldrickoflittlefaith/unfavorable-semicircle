"""Shared by this folder: reading colours, finding how long each colour lasts, and the scan over lags. Run everything from the project folder."""
import sys, os, glob, ctypes, subprocess, numpy as np
V = "viewer/composites/"; TMP = os.environ.get("TURNED_TMP", "/tmp/turned-shapes")
def raw(n): return np.fromfile(V + n + ".rgb", np.uint8).reshape(-1, 3).astype(np.float32)
def names():
    n = sorted(p[len(V):-4] for d in ("one-offs", "series", "clips") for p in glob.glob(f"{V}{d}/*.rgb")) + ["belt", "brine", "brother"]
    return n + sorted((p[len(V):-4] for d in ("belt", "brine", "brother") for p in glob.glob(f"{V}{d}/*.rgb")), key=lambda s: (s.split("/")[0], int(s.split("/")[1])))
def points(n): return np.load(f"{TMP}/q/{n.replace('/', '_')}.npy")
def blocks(d, h, size=6000, pct=90):
    """share of the large steps on their best place in h, judged block by block (the place may slip); the places"""
    t = max(2, np.percentile(d, pct)); w = d > t; hit = tot = 0; pl = []
    for a in range(0, len(d), size):
        c = np.bincount((np.flatnonzero(w[a:a + size]) + a) % h, minlength=h); pl.append(int(c.argmax()) if c.sum() >= 10 else -1)
        if c.sum() >= 10: hit += c.max(); tot += c.sum()
    return hit / max(tot, 1), pl, size
def hold(P):
    """-> kept colours, hold, share, note.  Rule of CHECKS.txt Q2.1, by blocks of 6,000 frames"""
    d = np.abs(np.diff(P, axis=0)).max(1); best = 1; sh = 0
    if len(d) < 60 or not d.any(): return P, 1, 0, "too short or flat"
    for h in range(2, 13):
        s, pl, size = max((blocks(d, h, 6000 if p == 90 else 60000, p) for p in (90, 99, 99.9)), key=lambda x: x[0] if sum(y >= 0 for y in x[1]) >= min(3, len(x[1])) else 0)
        if s > .8: best, sh, pls = h, s, pl
    if best > 1 and any(x >= 0 for x in pls):
        g = [x for x in pls if x >= 0]; last = g[0]; cut = []
        for b, x in enumerate(pls):
            last = x if x >= 0 else last; f = np.arange(b * size, min((b + 1) * size, len(d))); cut.append(f[f % best == last] + 1)
        cut = np.unique(np.r_[0, np.concatenate(cut), len(P)]); Q = np.add.reduceat(P, cut[:-1]) / np.diff(cut)[:, None]
        return Q, best, sh, f"place slips {sum(x != y for x, y in zip(g, g[1:]))} times"
    for h in range(4, 8):                                    # one repeat in h
        z = d <= 1; keep = np.ones(len(P), bool); ok = tot = 0
        for a in range(0, len(d), 600):
            q = np.arange(a, min(a + 600, len(d))); c = np.bincount(q[~z[q]] % h, minlength=h); k = c.argmin(); n = len(q) / h; ok += c[k] < .1 * n; tot += 1
            if c[k] < .1 * n: keep[q[q % h == k] + 1] = False
        if ok > .8 * tot and np.mean(~z) > .3: return P[keep], 1, ok / tot, f"one repeat in {h} dropped"
    return P, 1, 0, "every frame kept"
C = r"""
#include <math.h>
#include <string.h>
/* for every lag 0..nl-1: correlation over m pairs of |A_i-A_j| (given, a[k]) with |P_(i+L)-P_(j+L)| */
void scan(const float*x,const float*y,const float*z,const int*I,const int*J,const float*a,int m,long nl,float cap,float*out){
  double sa=0,saa=0; for(int k=0;k<m;k++){sa+=a[k];saa+=(double)a[k]*a[k];} double va=saa-sa*sa/m;
  enum{B=2048};
  #pragma omp parallel for schedule(dynamic,8) num_threads(2)
  for(long b=0;b<nl;b+=B){ float s[B],ss[B],sx[B]; memset(s,0,sizeof s);memset(ss,0,sizeof ss);memset(sx,0,sizeof sx); int n=nl-b<B?nl-b:B;
    for(int k=0;k<m;k++){ const float*x1=x+I[k]+b,*x2=x+J[k]+b,*y1=y+I[k]+b,*y2=y+J[k]+b,*z1=z+I[k]+b,*z2=z+J[k]+b; float q=a[k];
      for(int t=0;t<n;t++){ float u=x1[t]-x2[t],v=y1[t]-y2[t],w=z1[t]-z2[t],r=u*u+v*v+w*w,d=sqrtf(r); d=d<cap?d:cap; s[t]+=d; ss[t]+=d*d; sx[t]+=q*d; } }
    for(int t=0;t<n;t++){ double vb=ss[t]-(double)s[t]*s[t]/m, c=sx[t]-sa*s[t]/m; out[b+t]=(vb>1e-2*m&&va>1e-2*m)?c/sqrt(va*vb):0; } } }
"""
_l = None
def lib():
    os.makedirs(TMP, exist_ok=True); so = TMP + "/scan.so"
    if not os.path.exists(so): open(TMP + "/scan.c", "w").write(C); subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-shared", "-fPIC", "-o", so, TMP + "/scan.c", "-lm"], check=True)
    return ctypes.CDLL(so)
def scan_gpu(X, i, j, a, nl, cap):
    """the same sum on the graphics card, in blocks of lags; the point list stays on the card between calls"""
    global _g; import torch
    if _g is None or _g[0] is not X[0]: _g = (X[0], torch.stack([torch.from_numpy(x) for x in X]).cuda())                    # callers that pass the same three columns again pay once
    P = _g[1]; ti, tj = torch.from_numpy(i.astype(np.int64)).cuda(), torch.from_numpy(j.astype(np.int64)).cuda(); q = torch.from_numpy(a).double().cuda(); m = len(i); q = q - q.mean(); va = float((q * q).sum()); out = np.zeros(nl, np.float32); B = 1 << 17
    for b in range(0, nl, B):
        n = min(B, nl - b); s, ss, sx = (torch.zeros(n, device="cuda", dtype=torch.float64) for _ in range(3))
        for k in range(0, m, 64):
            L = torch.arange(b, b + n, device="cuda"); u, v = P[:, ti[k:k + 64, None] + L], P[:, tj[k:k + 64, None] + L]; d = (u - v).square_().sum(0).sqrt_().clamp_(max=cap); s += d.sum(0); ss += (d * d).sum(0); sx += (d * q[k:k + 64, None].float()).sum(0)
        vb = ss - s * s / m; ok = (vb > 1e-2 * m) & (va > 1e-2 * m); out[b:b + n] = torch.where(ok, sx / torch.sqrt(va * vb.clamp(min=1e-9)), torch.zeros_like(vb)).float().cpu().numpy()
    return out
_g = None
def scan(T, i, j, a, nl):
    """T target colours (n x 3, or three contiguous float32 columns); pairs of places i, j; their distances a; lags 0..nl-1"""
    global _l; _l = _l or (None if os.environ.get("TURNED_GPU") else lib()); f = np.ascontiguousarray; o = np.zeros(nl, np.float32); X = T if isinstance(T, list) else [f(T[:, k], np.float32) for k in range(3)]; p = lambda q: q.ctypes.data_as(ctypes.c_void_p); cap = float(np.percentile(a, 95)); i, j, a = f(i, np.int32), f(j, np.int32), f(np.minimum(a, cap), np.float32)
    assert max(i.max(), j.max()) + nl <= len(X[0]); 
    if os.environ.get("TURNED_GPU"): return scan_gpu(X, i, j, a, nl, cap)
    _l.scan(p(X[0]), p(X[1]), p(X[2]), p(i), p(j), p(a), len(i), ctypes.c_long(nl), ctypes.c_float(cap), p(o)); return o
def fit(A, B, block=None):
    """turn (or mirror) + one scale + shift from A to B, fitted on alternate blocks, scored on the others; also a free 3 x 3. The worst tenth of the points is left out, six times over, by the fit made without the held-out half"""
    m = len(A); block = block or max(5, min(1000, m // 20)); odd = np.arange(m) // block % 2 == 1; A, B = A.astype(float), B.astype(float); use = np.ones(m, bool)
    for it in range(7):
        o = odd & use; ca, cb = A[o].mean(0), B[o].mean(0); X, Y = A - ca, B - cb; u, s, vt = np.linalg.svd(Y[o].T @ X[o]); c = s.sum() / max((X[o] ** 2).sum(), 1e-9); r = u @ vt; e = Y - c * X @ r.T; q = (e ** 2).sum(1)
        if it < 6: use = np.where(odd, q <= np.percentile(q[odd], 90), q <= np.percentile(q[~odd], 90))
    h = ~odd & use; den = max(((Y[h] - Y[h].mean(0)) ** 2).sum(), 1e-9); mir = bool(np.linalg.det(r) < 0); q = -r if mir else r; ang = float(np.degrees(np.arccos(np.clip((np.trace(q) - 1) / 2, -1, 1))))
    M = np.linalg.lstsq(np.c_[X[o], np.ones(o.sum())], Y[o], rcond=None)[0]; f = Y[h] - np.c_[X[h], np.ones(h.sum())] @ M; sv = np.linalg.svd(M[:3], compute_uv=False); g = np.linalg.svd(X[o], compute_uv=False) / o.sum() ** .5
    return dict(held=float(1 - (e[h] ** 2).sum() / den), angle=ang, mirror=mir, scale=float(c), miss=float(np.sqrt((e[h] ** 2).mean())), free=float(1 - (f ** 2).sum() / den), sv=sv.round(2).tolist(), spread=g.round(1).tolist(), r=r, same=float(1 - ((B - A)[h] ** 2).sum() / den))
