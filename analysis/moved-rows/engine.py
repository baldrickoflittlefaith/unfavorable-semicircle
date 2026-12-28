"Shared: finds the sideways shift of each row on one part of the columns and judges it on the other part. See CHECKS.txt."
import numpy as np, numba as nb
D3 = ('fine', 'middle', 'coarse')
SET = {"fine": (1.5, 0.), "middle": (4., 1.5), "coarse": (10., 6.)}
def prepare(a):
    "h x w x 3, -1 = pixel not known -> colours x h x w with the row's local mean off, clipped at 3 sd; mask"
    a = a.astype(np.float32); m = (a[..., 0] >= 0).astype(np.float32); z = (np.where(a < 0, 0, a) * m[..., None]).transpose(2, 0, 1)
    def box(v):
        c = np.cumsum(np.pad(v, [(0, 0)] * (v.ndim - 1) + [(1, 0)]), -1, dtype=np.float64); n = v.shape[-1]; i = np.arange(n); return (c[..., np.minimum(i + 51, n)] - c[..., np.maximum(i - 50, 0)]).astype(np.float32)
    z = (z - box(z) / np.maximum(box(m), 1)) * m; n = max(m.sum(), 1); s = np.sqrt((z * z).sum((1, 2)) / n); z = np.where(s[:, None, None] > .5, z / np.maximum(s, .5)[:, None, None], 0); return np.clip(z, -3, 3).astype(np.float32), m
def onoff(a, level=50):
    "1 where any colour reaches the level; the same shape as prepare gives"
    m = (a[..., 0] >= 0).astype(np.float32); x = (a.max(2) >= level) * m; return np.stack([x, x * 0, x * 0]).astype(np.float32), m
def parts(w, g):
    lo, hi = (12, 40) if w >= 200 else (4, 12); p = np.zeros(w, np.float32); x = 0; k = int(g.integers(4))
    while x < w: n = int(g.integers(lo, hi + 1)); p[x:x + n] = k; k = (k + 1) % 4; x += n
    return p
def smooth(v, al, P):
    v = np.pad(v, [(0, 0)] * (v.ndim - 1) + [(P, P)])
    if al: k = int(3 * al + .5); x = np.arange(-k, k + 1); q = np.exp(-x * x / 2 / al / al); q /= q.sum(); from scipy.ndimage import correlate1d; v = correlate1d(v, q.astype(np.float32), axis=-1, mode="constant")
    return np.ascontiguousarray(v.astype(np.float32))
@nb.njit(fastmath=True)
def refer(r, base, d, Zs, Ms, wt, S, P, num, den, before):
    R = Ms.shape[0]; n = num.shape[1]; K = len(wt) - 1; num[:] = 0; den[:] = 0
    for q in range(max(0, r - K), r + 1 if before else min(R, r + K + 1)):
        if q == r: continue
        w = wt[abs(q - r)]; e = d[q] - base; o = P - S + e
        if e > P - S or e < S - P: continue
        for c in range(3):
            a = num[c]; b = Zs[c, q, o:o + n]
            for u in range(n): a[u] += w * b[u]
        b = Ms[q, o:o + n]
        for u in range(n): den[u] += w * b[u]
@nb.njit(fastmath=True)
def logs(num, den, ww, r2, a, bg):
    "dots: places the log likelihood ratio in num[0], and what every pixel pays in r2"
    q = np.log(1 - a)
    for u in range(len(den)): p = (num[0, u] + bg * a) / (den[u] + bg); l0 = np.log(1 - p) - q; num[0, u] = np.log(p / a) - l0; r2[u] = -2 * l0; ww[u] = den[u] / (den[u] + bg)
@nb.njit(fastmath=True)
def fit(Z, M, Zs, Ms, wt, S, P, d, rounds, hot, seed, greedy, bg, lim, dens):
    "changes d; returns the final score"
    np.random.seed(seed); R, W = M.shape; n = W + 2 * S; num = np.zeros((3, n), np.float32); den = np.zeros(n, np.float32); r2 = np.zeros(n, np.float32); ww = np.zeros(n, np.float32); lam = np.float32(1. if dens > 0 else .5); C = 1 if dens > 0 else 3; sc = np.zeros(2 * S + 1); var = 1. if dens > 0 else 3.; tot = 0.
    for k in range(-1 if greedy else 0, rounds):
        T = max(0., hot * (1 - 1.4 * k / rounds)) if k >= 0 else 0.; order = np.arange(R) if k < 0 else np.random.permutation(R); szr = 1e-9; srr = 1e-9; tot = 0.; res = 0.; cnt = 1e-9
        for r in order:
            nr = M[r].sum()
            if nr < 3: continue
            if lim == S: base = 0
            elif k < 0: base = 0 if r == 0 else d[r - 1]
            else: v = np.concatenate((d[max(0, r - 3):r], d[r + 1:r + 4])); base = int(np.round(np.median(v)))
            refer(r, base, d, Zs, Ms, wt, S, P, num, den, k < 0)
            if dens > 0: logs(num, den, ww, r2, dens, bg)
            else:
              for u in range(n): f = 1 / (den[u] + bg); num[0, u] *= f; num[1, u] *= f; num[2, u] *= f; ww[u] = den[u] * f; r2[u] = num[0, u] ** 2 + num[1, u] ** 2 + num[2, u] ** 2
            best = -1e30; bs = 0; bzr = 0.; brr = 0.; zz = 0.
            for c in range(3):
                for x in range(W): zz += Z[c, r, x] * Z[c, r, x]
            for s in range(-lim, lim + 1):
                o = S - s; zr = np.float32(0); rr = np.float32(0); w = np.float32(0)
                for c in range(C):
                    a = Z[c, r]; b = num[c, o:o + W]; t = np.float32(0)
                    for x in range(W): t += a[x] * b[x]
                    zr += t
                a = M[r]; b = r2[o:o + W]; e = ww[o:o + W]
                for x in range(W): rr += a[x] * b[x]; w += a[x] * e[x]
                f = nr / (w + .1 * nr); g = (lam * zr - .5 * lam * lam * rr) * f / var; sc[s + S] = g; v = g - (T * np.log(-np.log(np.random.random() + 1e-12) + 1e-12) if T > 0 else 0.)
                if v > best: best = v; bs = s; bzr = zr; brr = rr
            d[r] = base + bs; tot += sc[bs + S]; szr += bzr; srr += brr; res += zz; cnt += nr
        if dens == 0: lam = np.float32(min(1., max(.05, szr / srr))); var = max(.02, (res - 2 * lam * szr + lam * lam * srr) / cnt / 3) if dens == 0 else 1.
    return tot
@nb.njit(fastmath=True)
def judge(Z, M, Zs, Ms, wt, S, P, d, bg, dens):
    "for each row: sum of pixel x neighbours, of neighbours squared, of pixels squared, all over the pixels where neighbours are known"
    R, W = M.shape; n = W + 2 * S; num = np.zeros((3, n), np.float32); den = np.zeros(n, np.float32); r2 = np.zeros(n, np.float32); ww = np.zeros(n, np.float32); out = np.zeros((R, 4))
    for r in range(R):
        refer(r, d[r], d, Zs, Ms, wt, S, P, num, den, False); o = S
        if dens > 0:
            logs(num, den, ww, r2, dens, bg)
            for x in range(W): out[r, 0] += Z[0, r, x] * num[0, o + x]; out[r, 1] += M[r, x] * r2[o + x]; out[r, 2] += Z[0, r, x]; out[r, 3] += M[r, x] * ww[o + x]
            continue
        for x in range(W):
            if M[r, x] == 0: continue
            q = den[o + x]; f = 1 / (q + bg); w = q * f; a = 0.; b = 0.; e = 0.
            for c in range(3): v = num[c, o + x] * f; a += Z[c, r, x] * v; b += v * v; e += Z[c, r, x] ** 2
            out[r, 0] += a; out[r, 1] += b; out[r, 2] += e * (q > .02 * bg); out[r, 3] += w
    return out
def weights(sd): k = np.arange(int(2.5 * sd + .5) + 1); return np.exp(-k * k / 2 / sd / sd).astype(np.float32)
class Side:
    def __init__(s, z, m, p, sd, al, S, dots=False, q=None):
        "p: columns used; q: columns the neighbours may use (all, when judging)"
        s.M = np.ascontiguousarray(m * p); s.Z = np.ascontiguousarray(z * s.M); s.S = S; s.P = 3 * S + 1; n = s.M if q is None else m * q; s.Zs = smooth(s.Z if q is None else z * n, al, s.P); s.Ms = smooth(n, al, s.P); s.wt = weights(sd); s.bg = np.float32(1.5 if dots else .3 * s.wt[1:].sum()); s.dens = float(np.clip(s.Z[0].sum() / max(s.M.sum(), 1), .001, .999)) if dots else 0.
    def find(s, seed=0, rounds=30, hot=2.5, lim=None):
        best = None
        for greedy in (0, 1):
            d = np.zeros(s.M.shape[0], np.int64); L = fit(s.Z, s.M, s.Zs, s.Ms, s.wt, s.S, s.P, d, rounds, hot, seed + greedy, greedy, s.bg, s.S if lim is None else lim, s.dens)
            if best is None or L > best[0]: best = (L, d.copy())
        return best[1]
    def judge(s, d): return judge(s.Z, s.M, s.Zs, s.Ms, s.wt, s.S, s.P, np.asarray(d).astype(np.int64), s.bg, s.dens)
def like(j, dots=False):
    if dots: return (j[:, 0].sum() - .5 * j[:, 1].sum()) / max(j[:, 2].sum(), 1)
    return j[:, 0].sum() / np.sqrt(max(j[:, 1].sum() * j[:, 2].sum(), 1e-9))
def gain(j, dots=False):
    if dots: return j[:, 0] - .5 * j[:, 1]
    l = np.clip(j[:, 0].sum() / max(j[:, 1].sum(), 1e-9), 0, 1); return (2 * l * j[:, 0] - l * l * j[:, 1]) / np.maximum(j[:, 3], 1e-9) * (j[:, 3] > .5) * np.sqrt(j[:, 3])
def zed(u, v, R):
    b = 10 if R >= 105 else 5; q = u - v; n = len(q) // b; q = q[:n * b].reshape(n, b).sum(1) if n > 3 else q; c = 3 * np.median(abs(q)); q = np.clip(q, -c, c); s = q.std(ddof=1); return float(q.mean() / (s / np.sqrt(len(q)))) if s > 0 else 0.
def slow(d):
    from scipy.ndimage import median_filter; R = len(d); k = 21 if R >= 105 else max(5, R // 5 | 1); return np.round(median_filter(d.astype(float), k, mode="nearest")).astype(int)
def test(a, settings=SET, seed=1, orders=100, folds=(0, 1, 2, 3), rounds=20, span=30):
    "a: h x w x 3. Returns setting -> results (all quarters joined)"
    zc, m = prepare(a); zd, _ = onoff(a); dark = 1 - zd[0].sum() / max(m.sum(), 1); R, W = m.shape; S = min(60, W // 4); g = np.random.default_rng(seed); p = parts(W, g); out = {}
    for nm, (sd, al) in [(k, v) for k, v in settings.items()] + ([('dots ' + k, (v[0], max(v[1], 1.))) for k, v in settings.items()] if .1 <= dark <= .99 else []):
        dots = nm[:4] == 'dots'; z = zd if dots else zc
        T = {i: Side(z, m, (p != i).astype(np.float32), sd, al, min(S, span) if dots else S, dots) for i in folds}; J = {k: [] for k in "0fsm"}; D = []; E = []; X = np.zeros((orders, 3))
        for i in folds:
            d = T[i].find(seed + 10 * i, rounds); q = slow(d); D.append(d); B = Side(z, m, (p == i).astype(np.float32), sd, al, min(S, span) if dots else S, dots, p * 0 + 1); e = T[i].find(seed + 10 * i, rounds, 1., 1); E.append(e)
            for k, v in (("0", d * 0), ("f", d), ("s", q), ("m", e)): J[k].append(B.judge(v))
            for o in range(orders): X[o] += B.judge(q + g.permutation(d - q))[:, :3].sum(0)
        n0 = {k: sum(gain(x, dots) for x in J[k]).sum() for k in "sm"}; J["s"] = J["m"] if n0["m"] > n0["s"] else J["s"]
        L = {k: like(np.concatenate(v), dots) for k, v in J.items()}; G = {k: sum(gain(x, dots) for x in v) for k, v in J.items()}; Lx = (X[:, 0] - .5 * X[:, 1]) / max(X[0, 2], 1) if dots else X[:, 0] / np.sqrt(np.maximum(X[:, 1] * X[:, 2], 1e-9))
        qk = np.mean([np.mean(abs(d - slow(d)) >= 2) for d in D]); q1 = np.mean([np.mean(abs(d - slow(d)) >= 1) for d in D]); same = np.mean(abs((D[0] - slow(D[0])) - (D[1] - slow(D[1]))) <= 1)
        r = dict(L0=L["0"], Lf=L["f"], Ls=L["s"], Lx=float(Lx.max()), zfs=zed(G["f"], G["s"], R), zf0=zed(G["f"], G["0"], R), zs0=zed(G["s"], G["0"], R), quick=float(qk), any=float(q1), same=float(same), d=D, S=S, smooth=E)
        r["cls"] = "MOVED" if L["f"] > 0 and r["zfs"] >= 5 and r["zf0"] >= 5 and L["f"] > r["Lx"] and qk >= .1 else "SLOW" if L["s"] > 0 and r["zs0"] >= 5 else "-"; out[nm] = r
    return out
def best(o): return max(o, key=lambda k: (o[k]["cls"] == "MOVED", o[k]["cls"] == "SLOW", o[k]["zfs"]))
def move(a, d):
    "row r moved d(r) pixels to the right, round the edge"
    return np.stack([np.roll(x, int(k), 0) for x, k in zip(a, d)])
def back(a, d): return move(a, -np.asarray(d))
def line(o):
    k = best(o); r = o[k]; return f"{r['cls']:5s} {k:11s} L0 {r['L0']:.3f} found {r['Lf']:.3f} slow {r['Ls']:.3f} orders<= {r['Lx']:.3f} | z found-slow {r['zfs']:5.1f} found-0 {r['zf0']:5.1f} slow-0 {r['zs0']:5.1f} | quick>=2 {r['quick']:.2f} >=1 {r['any']:.2f} parts agree {r['same']:.2f}"
