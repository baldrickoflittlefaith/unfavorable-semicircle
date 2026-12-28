"""The marks of CHECKS.txt for one scan (file written by under.py). Functions only; used by table.py, plant.py and draw.py."""
import numpy as np
rng = np.random.default_rng(20261225)

def maps(z, k):
    """Average depth under black at each place, what the surroundings predict, and the remainder for each half. Places seldom black (under 20 frames) are left out."""
    m, e, p = z[k + "m"], z[k + "e"], z[k + "p"]; ok = (m.min(0) >= min(20, max(1, m.max() / 4)))
    f = lambda x: np.where(ok, x.sum(0) / np.maximum(m.sum(0), 1), np.nan)
    r = np.where(ok, (e - p) / np.maximum(m, 1), np.nan); return f(e), f(p), f(e - p), r[0], r[1], ok

def neighbors(x):
    a = np.concatenate([x[:, :-1].ravel(), x[:-1].ravel()]); b = np.concatenate([x[:, 1:].ravel(), x[1:].ravel()]); k = np.isfinite(a) & np.isfinite(b)
    return corr(a[k], b[k])
def corr(a, b):
    k = np.isfinite(a) & np.isfinite(b); a, b = a[k], b[k]
    return np.corrcoef(a, b)[0, 1] if len(a) > 9 and a.std() > 1e-9 and b.std() > 1e-9 else np.nan

def inside(z, k, shuffles=1000):
    if k + "m" not in z or z[k + "e"].sum() == 0: return None
    a, p, r, h0, h1, ok = maps(z, k)
    if ok.sum() < 30 or np.nanstd(r) < 1e-9: return None
    s = neighbors(r); v = r[ok]; q = []
    for _ in range(shuffles): x = r.copy(); x[ok] = rng.permutation(v); q.append(neighbors(x))
    z_ = (s - np.mean(q)) / np.std(q); span = np.subtract(*np.percentile(v, [99, 1])); half = corr(h0, h1)
    return dict(share=float(z[k + "share"]), places=int(ok.sum()), neighbors=s, z=z_, halves=half, span=span, deepest=float(np.nanmax(a)), out=bool(z_ >= 5 and half >= .5 and span >= 1))

def lagged(x, w, L):
    """Likeness of x with itself L places later (L may be a fraction), over places where w is true at both ends."""
    n = len(x); i = np.arange(n - int(np.ceil(L)) - 1); j = np.floor(i + L).astype(int); f = L - np.floor(L)
    b = (1 - f) * x[j] + f * x[j + 1]; k = w[i] & w[j] & (w[j + 1] | (f == 0)); a, b = x[i][k], b[k]
    return (np.corrcoef(a, b)[0, 1] if k.sum() > 50 and a.std() > 1e-9 and b.std() > 1e-9 else np.nan), int(k.sum())

def under(g, k):
    """Ground, turned over for the bright end."""
    return g[:, 1] if k == "lo_" else 251 - g[:, 1]

def left(g, k):
    """Depth of the ground under black, less the average of black frames that look the same and follow a frame of the same brightness."""
    y = under(g, k); d = np.maximum(16 - y, 0); w = y < 16.5; c = np.clip(y, 16, 235)
    key = np.stack([c // 4, g[:, 3] // 4, g[:, 4] // 4, np.r_[c[:1], c[:-1]] // 32], 1).astype(int); _, u = np.unique(key, axis=0, return_inverse=True); u = u.ravel()
    n = np.bincount(u, w); m = np.bincount(u, d * w) / np.maximum(n, 1); return d, w, np.where(w, d - m[u], 0), u

def composite(g, k, L=None, shuffles=200):
    d, w, r, u = left(g, k)
    if w.sum() < 100 or d[w].std() < 1e-6: return None
    order = np.flatnonzero(w)
    def mix(x, groups):  # shuffle inside groups of black frames
        y = x.copy(); o = order[np.argsort(u[order], kind="stable")] if groups else order
        if groups: p = o[np.lexsort((rng.random(len(o)), u[o]))]
        else: p = rng.permutation(o)
        y[o] = x[p]; return y
    def best(x):
        if L: return lagged(x, w, L)[0], L
        n = len(x); m = 1 << int(2 * n).bit_length(); a = x - x[w].mean(); a = np.where(w, a, 0); q = np.fft.irfft(np.abs(np.fft.rfft(a, m)) ** 2, m)[:n // 3]; c = np.fft.irfft(np.abs(np.fft.rfft(w.astype(float), m)) ** 2, m)[:n // 3]
        s = np.where(c > 50, q / np.maximum(c, 1), 0) / a[w].var(); s[:20] = -1; i = int(np.argmax(s)); return s[i], i
    s1, _ = best(d); q1 = [best(mix(d, 0))[0] for _ in range(shuffles)]; s2, at = best(r); q2 = [best(mix(r, 1))[0] for _ in range(shuffles)]
    z = lambda s, q: (s - np.mean(q)) / np.std(q)
    return dict(black=int(w.sum()), deepest=float(d.max()), spread=float(d[w].std()), row=at, score=s1, score_z=z(s1, q1), rest=s2, rest_z=z(s2, q2), chance=float(np.mean(q2)), out=bool(s2 >= .05 and z(s2, q2) >= 6))
