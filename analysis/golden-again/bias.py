"""bias.py OUT : how much too low or high are known bytes read in GOLDEN, beyond what artificial records show? Every second kind of record."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np, meanwave as mw; from meanwave import X, P, KM, S, Z, V, model, good, grp, n, at, solve; from date import FIX
rng = np.random.default_rng(4); pick = [np.flatnonzero(grp == j)[0] for j in range(0, n, 2)]; k = np.flatnonzero((X > 190) & (X < 334)); RES = [np.where(good[i, k], Z[i, k]-model[i, k], np.nan) for i in range(len(Z))]; RES = [r[np.isfinite(r) & (abs(r) < 6)] for r in RES]; RES = [r for r in RES if len(r) > 300]
z, m = Z[:, k][good[:, k]], model[:, k][good[:, k]]; print("measured less model by height of the model:", " ".join("%d-%d: %+.2f" % (a, b, (z-m)[(m >= a) & (m < b)].mean()) for a, b in ((2, 20), (20, 60), (60, 100), (100, 140), (140, 180), (180, 210), (210, 235), (235, 250))))
POS = [243, 245, 246, 251, 252, 253, 254, 256, 257, 201, 217, 273, 301, 98, 106]; sol = {i: solve(i, {})[0] for i in pick}
def estimate():
    o = []
    for p in POS:
        fr = tuple(range(p-6, p+2)); t = FIX[p]; M = []; Q = []; D = (t-1, t, t+1)
        for i in pick: M.append(solve(i, {}, fr)[0][at(p)]); Q.append([solve(i, {p: d, p+1: FIX[p+1]}, tuple(a for a in fr if a < p))[1] for d in D])
        q = np.polyfit((-1, 0, 1), np.array(Q).sum(0), 2); o.append((np.median(M)-t, -q[1]/2/q[0]))
    return np.array(o)
A = estimate()
for i in pick:
    w = np.clip(KM@sol[i]+S, -1, 256); m = 0; e = np.empty(len(X))
    while m < len(X): r = RES[rng.integers(len(RES))]; r = r[:len(X)-m]; e[m:m+len(r)] = r; m += len(r)
    Z[i] = w+e
B = estimate(); t = np.array([FIX[p] for p in POS])
for p, v, a, b in zip(POS, t, A, B): print("   +%d true %3d: median %+.2f (artificial %+.2f), lowest point %+.2f (%+.2f)" % (p, v, *(a[0], b[0], a[1], b[1])))
for c, nm in ((0, "median"), (1, "lowest point")): d = (A-B)[:, c]; X1 = np.c_[t-209., np.ones(len(t))]; q, *_ = np.linalg.lstsq(X1, d, rcond=None); s = np.sqrt(((d-X1@q)**2).sum()/(len(t)-2)); print("%s: real less artificial at 209: %+.2f, slope %+.4f; scatter of one byte round the line %.2f, error of the line at 209 %.2f" % (nm, q[1], q[0], s, s*np.sqrt(np.linalg.inv(X1.T@X1)[1, 1])))
