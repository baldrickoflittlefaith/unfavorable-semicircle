"""M1: how exact are the six hues?   nice PYTHON -B analysis/breadth-dither/amount.py WORK > analysis/breadth-dither/amount.txt   (WORK holds hues.npz of analysis/breadth-hidden/hues.py)"""
import sys; sys.path[:0] = ["analysis/breadth-dither", "analysis/breadth-hidden"]; sys.argv, A = sys.argv[:1], sys.argv[1:]; from stats import *
def source(x, A, S, W=1376): return ((2 * ((2 * x + 1) * A // (2 * W)) + 1) * S) // (2 * A)
def rows(y): return (2 * (y + 1) + 1) * 128 // 428
z = np.load(A[0] + "/hues.npz"); en = z["en"]; k = (en >= 0) & (en < 293088) & z["wide"]; e = en[k]; sy, sx = rows(e // 1376), source(e % 1376, 1370, 1024); O, Q, h, p = (z[c][k] for c in ("O", "Q", "h", "p")); lo, hi = Q.min(1), Q.max(1); s = hi - lo; st = H0[sy, sx]; print("frames used:", len(e), "; agree with source-hues.npz:", round(float((st == h)[(st >= 0) & (p > .95)].mean()), 3))
a, n = share(np.isin(H0, (0, 1, 5)), H0 >= 0); u, _ = share(H0 == 6, H0 >= 0); Z = np.where((a < .5) & (n > 24.5), 1, np.where((u < .5) & (n > 24.5), 2, 0))[sy, sx]
T = (O - lo[:, None]) / s[:, None]; NM = "red yellow green cyan blue magenta unchanged".split()
for zi, zn in ((1, "patches without red"), (2, "patches without unchanged"), (0, "other places")):
    for c in range(6):
        m = (Z == zi) & (st == c) & (sx > 1) & (sx < 1022)
        if m.sum() < 30: continue
        w = s[m] ** 2; v = (T[m] * w[:, None]).sum(0) / w.sum(); se = np.sqrt((((T[m] - v) * w[:, None]) ** 2).sum(0)) / w.sum(); print(f"{zn}, {NM[c]}: {m.sum()} frames; place of red green blue", v.round(4).tolist(), "standard errors", se.round(4).tolist())
