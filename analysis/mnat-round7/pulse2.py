"""pulse2.py : step A, second form. Long pulse (90 values each way), ideal + correction, from the stretch at 100 a second (43 rounds, closed loop)"""
from lib7 import *
import solve as S
BL = np.roll(B, 701)                                                      # the loop as clean-left/solve.py counts it
def loop100(n=0, kind="webm", a=724.6, b=1056., s=.7841, r=338246.985, p=0., rounds=range(1, 42)):
    x = left(video(n, kind), a, b); i = np.arange(len(x)); u = np.arange(767)[:, None] + np.arange(PH)[None] / PH; return np.median([np.interp(s * FS + r * (m + (u + p) / 767), i, x) for m in rounds], 0) + 128
if __name__ == "__main__":
    ctx = lambda v: np.r_[v[-LAG:], v, v[:LAG]]; best = []
    for p in np.arange(-.04, .0401, .01):
        Y = loop100(p=p)
        for cut in (.948, .9545, .961): best.append((fit([ctx(BL)], [Y], ridge=1e4, base=ideal(cut))[1], round(p, 3), cut))
    print("ideal pulse, start, cut:", sorted(best)[:3]); e, p, cut = min(best); Y = loop100(p=p)
    for ridge in (1000, 100, 30, 10, 3, 1, .1):
        # left out: every sixth block of 32 values as rows
        bl = (np.arange(767) // 32) % 6; R = rows(ctx(BL)); err = []
        for k in range(6):
            tr = np.flatnonzero(bl != k); te = np.flatnonzero(bl == k); base = ideal(cut)
            for q in range(PH):
                y = Y[tr, q]; X = np.c_[R[tr], np.ones(len(tr))]; m0 = X @ base[q]; use = (y > FLOOR); A = X[use]; h = base[q] + np.linalg.solve(A.T @ A + ridge * len(A) * np.diag(np.r_[np.ones(2 * LAG + 1), 0]), A.T @ (y - m0)[use]); m = np.c_[R[te], np.ones(len(te))] @ h; yt = Y[te, q]; err.append(np.where(yt > FLOOR, m - yt, np.maximum(m - FLOOR, 0)))
        print("ridge %g: misfit in the fit %.3f, on blocks left out %.3f" % (ridge, fit([ctx(BL)], [Y], ridge=ridge, base=ideal(cut))[1], np.sqrt((np.concatenate(err) ** 2).mean())))
