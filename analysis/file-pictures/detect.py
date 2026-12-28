"""detect.py: the detector of CHECKS.txt (third form), used by the other programs of this folder. scan(values) gives the candidate places with 20 numbers each; judge() gives their scores by the learned rule."""
import numpy as np
from scipy import fft as sf
WINDOWS = (1024, 4096, 16384, 65536, 262144); STEPS = (1, 2, 3, 4)
NAMES = "V H D C F planes V2 H2 weakest strongest seam equal_side equal_down steady shorter shoulder rows pixels ratio p peak".split()
USE = [i for i, n in enumerate(NAMES) if not n.startswith("equal")]      # third form: the two shares of equal neighbours are not used
def like(a, b):
    s = np.sqrt((a*a).sum()*(b*b).sum()); return float((a*b).sum()/s) if s > 1e-9 else 0.
def run(s):
    """longest strong run in a row of scores (largest sum)"""
    best = (0, 0, 0); a = 0; t = 0.
    for i, x in enumerate(s):
        if t <= 0: t = 0.; a = i
        t += x
        if t > best[0]: best = (t, a, i+1)
    return best[1], best[2]
def numbers(v, dv, s, N, w, p, c, cw, peak):
    """the rows round a window that belong together, and the 20 numbers of CHECKS.txt; None if fewer than 8 rows"""
    a = s-min(s, (N//2)//w*w); b = min(len(v), s+N+N//2); h = (b-a)//w
    if h < 8: return None
    d = dv[a:a+h*w].reshape(h, w); lim = np.percentile(np.abs(d), 99)+1e-6; d = np.clip(d, -lim, lim); e = (d*d).sum(1); g = np.maximum(np.sqrt(e[:-1]*e[1:]), .02*e.mean()+1e-9); r = (d[:-1]*d[1:]).sum(1)/g; i, j = run(r-.5*cw)
    if j-i < 7: return None
    q = v[a+i*w:a+(j+1)*w].reshape(-1, w).astype("f8"); eqs = float((np.abs(q[:, p:]-q[:, :-p]) < 1.5).mean()); eqd = float((np.abs(q[1:]-q[:-1]) < 1.5).mean()); lo, hi = np.percentile(q, (1, 99))
    if hi-lo < 1e-6: return None
    q = np.clip(q, lo, hi); st = np.abs(np.diff(np.r_[q.ravel()][:len(q)*w-p].reshape(-1)[:(len(q)-1)*w+1])).reshape(-1, w).mean(0); seam = float(st.max()/(np.median(st)+1e-3*(hi-lo)))
    q = q-q.mean(0)
    for k in range(p): q[:, k::p] -= q[:, k::p].mean(1, keepdims=True)
    z = q[:, :w//p*p]; pl = [z[:, k::p] for k in range(p)]; planes = np.mean([like(pl[k], pl[k+1]) for k in range(min(p, 3)-1)]) if p > 1 else np.nan
    if p == 4: planes = max(planes, np.mean([like(pl[1], pl[2]), like(pl[2], pl[3])]))
    V = like(q[:-1], q[1:]); H = like(q[:, :-p], q[:, p:]); D = (like(q[:-1, :-p], q[1:, p:])+like(q[:-1, p:], q[1:, :-p]))/2; t = max(2, len(q)//3); F = like(q[:-t], q[t:]); V2 = like(q[:-2], q[2:]); H2 = like(q[:, :-2*p], q[:, 2*p:])
    pv = [min(like(y[:-1], y[1:]), like(y[:, :-1], y[:, 1:])) for y in pl]; x, y = q[:-1], q[1:]; e = (q*q).sum(0); ok = e > .05*e.mean(); C = float(np.median(((x*y).sum(0)/np.maximum(np.sqrt((x*x).sum(0)*(y*y).sum(0)), 1e-9))[ok]))
    f = d[i:j+1].ravel(); m = len(f)//2; far = 0
    for g in (f[:m], f[m:]):
        ls = [l for l in range(w-4*p, w+4*p+1) if 8 <= l < len(g)-8]
        if ls:
            k = [like(g[:-l], g[l:]) for l in ls]; o = int(np.argmax(k)); far = max(far, abs(ls[o]-w)/p if k[o] > .3*cw else 0)
    lo = max(16, 4*p); sh = c[lo:w//2+1]; short = float(sh.max()/cw) if len(sh) else 0.; n = len(q)
    return (a+i*w, n*w), [V, H, D, C, F, planes, V2, H2, min(pv), max(pv), seam, eqs, eqd, far, short, float(max(c[w-p], c[w+p])/cw), np.log2(n), np.log2(w/p), np.log2(n/(w/p)), p, peak]
def scan(v, windows=WINDOWS, steps=STEPS, tops=4):
    """list of (start, values, w, p, window) and array of numbers"""
    v = np.asarray(v, "f4"); at = []; X = []
    for N in windows:
        if len(v) < N+4: continue
        M = min(8192, N//8); st = np.unique(np.r_[np.arange(4, len(v)-N+1, N//2), len(v)-N])
        for p in steps:
            dv = np.zeros_like(v); dv[p:] = v[p:]-v[:-p]; k = max(1, 2**19//N); first = 16*p
            if first > M: continue
            for a in range(0, len(st), k):
                S = st[a:a+k]; B = np.stack([dv[s:s+N] for s in S]); lim = np.percentile(np.abs(B), 99, axis=1, keepdims=True)+1e-6; B = np.clip(B, -lim, lim); B = B-B.mean(1, keepdims=True); e = (B*B).sum(1)
                c = sf.irfft(np.abs(sf.rfft(B, 2*N, axis=1))**2, 2*N, axis=1)[:, :M+6*p+1]/np.maximum(e, 1e-9)[:, None]*(N/(N-np.arange(M+6*p+1.))); off = [3*p, 4*p, 5*p, 6*p]
                side = np.max([c[:, first-o:M+1-o] for o in off]+[c[:, first+o:M+1+o] for o in off], 0); pk = c[:, first:M+1]-side
                for i, s in enumerate(S):
                    if e[i] <= 1e-6: continue
                    r = pk[i].copy()
                    for _ in range(tops):
                        j = int(r.argmax()); y = float(r[j])
                        if y < .03: break
                        W = first+j; r[max(0, j-p):j+p+1] = -1; n = numbers(v, dv, int(s), N, W, p, c[i], max(float(c[i, W]), .01), y)
                        if n: at.append(n[0]+(W, p, N)); X.append(n[1])
    return at, np.array(X, "f4").reshape(-1, len(NAMES))
def judge(rule, X):
    if not len(X): return np.zeros(0)
    return np.mean([r.decision_function(X[:, USE]) for r in rule], 0)
def places(at, z, X, limit, apart=0):
    """the places over the limit, the best one where several overlap: (score, start, values, w, p, window, numbers)"""
    g = sorted([(float(z[i]),)+tuple(at[i])+(X[i],) for i in np.flatnonzero(z > limit)], key=lambda r: -r[0]); keep = []
    for r in g:
        if not any(r[1] < k[1]+k[2]+apart and k[1] < r[1]+r[2]+apart for k in keep): keep.append(r)
    return keep
