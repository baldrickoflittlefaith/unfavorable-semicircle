"""python -B blend.py > blend.txt : change 9 of CHECKS.txt. Writes SCRATCH/blend.npz."""
from lib import *
import cells
A, C, free, N = cells.A, cells.C, cells.free2, cells.N; yy, xx = np.nonzero(free); v, w, px, py = 2.89, 2.90, 0.0, 6 * 2.90 / 8  # the best of cells.txt
n = len(yy); W = 160
def cell(i): dx, dy = min(i, 51) * v, max(i - 51, 0) * v; return (np.floor((yy - dy + py) / w).astype(int) + 60) * W + np.floor((xx - dx + px) / w).astype(int) + 90
K = np.array([cell(i) for i in range(N)]); out = np.arange(N) % 5 == 2; tr = np.flatnonzero(~out); te = np.flatnonzero(out)
def fit(X, times, one, use, it=30, lam=2.0):
    Y = X[use][:, yy, xx]; k = K[use]; T = len(use); s = Y.mean(0); base = 0 if times else 0; M = np.ones((W * W, 3)) if times else np.zeros((W * W, 3)); cnt = np.bincount(k.ravel(), minlength=W * W)
    acc = lambda q: np.stack([np.bincount(k.ravel(), q[..., c].ravel(), W * W) for c in range(3)], 1)
    for _ in range(it):
        if times:
            num, den = acc(Y * s), acc(np.broadcast_to(s * s, Y.shape))
            if one: num = num.sum(1, keepdims=True).repeat(3, 1); den = den.sum(1, keepdims=True).repeat(3, 1)
            M = (num + lam * 50) / (den + lam * 50); M[cnt == 0] = 1; m = M[k]; s = (Y * m).sum(0) / ((m * m).sum(0) + 1e-6)
        else:
            q = acc(Y - s) / (cnt[:, None] + lam); M = q.mean(1, keepdims=True).repeat(3, 1) if one else q; s = (Y - M[k]).mean(0)
    return s, M, cnt
def test(X, times, one, judge=None):
    s, M, cnt = fit(X, times, one, tr); e, l = [], []
    for i in te: ok = cnt[K[i]] > 0; p = s * M[K[i]] if times else s + M[K[i]]; y = (X if judge is None else judge)[i][yy, xx]; e.append(((p - y)[ok] ** 2).mean()); l.append(cells.like(p[ok], y[ok]))
    return np.array(e), np.array(l)
if __name__ == "__main__":
    for tag, X in (("copy in use", A), ("reupload", C)):
        R = {n_: test(X, *q) for n_, q in {"ADD": (0, 0), "ADD 1": (0, 1), "TIMES 3": (1, 0), "TIMES 1": (1, 1)}.items()}
        for k, (e, l) in R.items(): print(f"{tag}, {k}: error {e.mean():.1f}, likeness {np.median(l):.3f}, smaller error than ADD in {(e < R['ADD'][0]).sum()} of 17")
    a, b = fit(A, 1, 1, np.arange(N)), fit(C, 1, 1, np.arange(N)); q = a[2] >= 5; print("the sliding brightness from the two copies:", round(cells.like(a[1][q, 0], b[1][q, 0]), 3), "; cells", q.sum()); np.savez(S / "blend.npz", s=a[0], M=a[1][:, 0].reshape(W, W), cnt=a[2].reshape(W, W), s2=b[0], M2=b[1][:, 0].reshape(W, W), yy=yy, xx=xx, M3=fit(A, 1, 0, np.arange(N))[1].reshape(W, W, 3), add=fit(A, 0, 0, np.arange(N))[1].reshape(W, W, 3))
