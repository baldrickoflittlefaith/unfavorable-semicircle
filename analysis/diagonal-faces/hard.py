"""Second test: how hard a list is, after the video, without the path.   WORK=... PYTHON -B hard.py NAME...     from the project folder"""
import sys; sys.path[:0] = ["analysis/diagonal-faces", "analysis/diagonal-shape"]; from path import *; from common import rgb, L
def hard(X, F): T = rgb(X); e = np.sort(L(T - np.roll(T, -1, 1)), 1)[:, 1]; M = T[F:].mean(1); return [(e > 2.8).mean(), (np.abs(X - np.roll(X, -1, 1)) > T4).any(-1).all(1).mean(), np.median(e), np.median(L(M[50:] - M[:-50]))]
if __name__ == "__main__":
    d = hard(load("diagonal"), 2613); print("DIAGONAL: h1 %.3f h2 %.3f h3 %.2f h4 %.2f" % tuple(d))
    for n in sys.argv[1:]: h = hard(load(n), int(np.load(f"{W}/{n}-F.npy"))); print(f"{n}: h1 %.3f h2 %.3f h3 %.2f h4 %.2f" % tuple(h), "| as hard as DIAGONAL:", bool(h[0] <= d[0] + .02 and h[1] <= d[1] + .02 and h[2] <= d[2] + .1 and h[3] <= 1.1 * d[3]), flush=True)
