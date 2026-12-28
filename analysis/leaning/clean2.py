"""CLEAN again, all distances from 1 to 24 rows. Later addition 2.   PY -B analysis/leaning/clean2.py > analysis/leaning/clean2.txt"""
import numpy as np
a = np.load("analysis/shared-sources/set.npz")["CLEAN"].reshape(-1, 3).astype(float); m = (a[:, 0] >= 0).astype(float); y = np.maximum(a, 0).mean(1); k = np.ones(81); z = (y - np.convolve(y * m, k, "same") / np.maximum(np.convolve(m, k, "same"), 1)) * m; z /= z.std(); W, N = 512, len(z); D = np.arange(-20, 21); g = np.random.default_rng(3); K = range(1, 25)
def curves(z, cuts):
    "cuts x steps: sum over pairs that straddle the cut"
    out = np.zeros((len(cuts), len(D)))
    for j, d in enumerate(D):
        for r in K: L = r * W + d; q = z[:N - L] * z[L:]; c = np.r_[0, np.cumsum(q)]; lo = np.clip(np.array(cuts) - L, 0, N - L); hi = np.clip(np.array(cuts), 0, N - L); out[:, j] += (c[hi] - c[lo]) / np.maximum(hi - lo, 1)
    return out
J = np.arange(1, 8) * 32771; IN = np.array([p for p in range(4096, N - 4096, 512) if np.abs(p - J).min() > 25 * W]); law = curves(z, IN).mean(0)
def slide(c):
    best = []
    for e in np.arange(-8, 8.01, .25): q = np.interp(D - e, D, law); s = np.abs(D) <= 11; best.append(np.corrcoef(q[s], c[s])[0, 1])
    return -8 + .25 * int(np.argmax(best)), max(best)
C = curves(z, J); r = [slide(C[g.integers(0, 7, 7)].mean(0))[0] for _ in range(1000)]; print("cuts far from joins:", len(IN), "| set.npz: colours too many at a join %.2f (likeness %.2f), 90%% of redraws %.2f to %.2f" % (*slide(C.mean(0)), *np.quantile(r, [.05, .95])))
v = []
for t in range(100):
    p = np.sort(g.choice(IN, 7, replace=False)); q = np.insert(z, np.repeat(p, 3), 0)[:N]; v.append(slide(curves(q, p + 3 * np.arange(7)).mean(0))[0])
v = np.array(v); print("control, 3 colours put in at 7 places: within 1 of 3 in %d of 100, middle %.2f, 90%% %.2f to %.2f" % ((np.abs(v - 3) <= 1).sum(), np.median(v), *np.quantile(v, [.05, .95])))
