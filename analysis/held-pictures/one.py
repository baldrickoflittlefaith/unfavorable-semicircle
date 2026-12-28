"""python -B one.py > one.txt : change 12 of CHECKS.txt. One picture times a moved copy of itself. Writes SCRATCH/one.npz."""
from lib import *
import blend, cells
A, C, N, yy, xx = blend.A, blend.C, blend.N, blend.yy, blend.xx; v, w, px, py, W = blend.v, blend.w, blend.px, blend.py, blend.W; tr, te = blend.tr, blend.te; K = blend.K
r0 = np.floor((yy + py) / w).astype(int) + 60; c0 = np.floor((xx + px) / w).astype(int) + 90
def fit(X, dr, dc, use, it=40, lam=30.):
    Y = X[use][:, yy, xx]; k = K[use]; s = (r0 - dr) * W + (c0 - dc); P = np.full((W * W, 3), np.sqrt(Y.mean())); n = np.bincount(k.ravel(), minlength=W * W) + len(use) * np.bincount(s, minlength=W * W); kk = k.ravel()
    for _ in range(it):
        a, b = P[s], P[k]; num = np.stack([np.bincount(kk, (Y[..., c] * a[None, :, c]).ravel(), W * W) + np.bincount(s, (Y[..., c] * b[..., c]).sum(0), W * W) for c in range(3)], 1)
        den = np.stack([np.bincount(kk, np.broadcast_to(a[None, :, c] ** 2, Y.shape[:2]).ravel(), W * W) + np.bincount(s, (b[..., c] ** 2).sum(0), W * W) for c in range(3)], 1); mu = np.sqrt(max(Y.mean(), 1e-6)); P = np.sqrt(P * np.maximum(num + lam * mu, 1e-3) / (den + lam))
    return P, n, s
def test(X, dr, dc):
    P, n, s = fit(X, dr, dc, tr); e, l = [], []
    for i in te: ok = n[K[i]] > len(tr) // 9; p = P[s] * P[K[i]]; y = X[i][yy, xx]; e.append(((p - y)[ok] ** 2).mean()); l.append(cells.like(p[ok], y[ok]))
    return float(np.mean(e)), float(np.median(l))
if __name__ == "__main__":
    for tag, X in (("copy in use", A), ("reupload", C)):
        q = sorted((*test(X, dr, dc), dr, dc) for dr in range(33, 40) for dc in range(34, 41)); t = blend.test(X, 1, 0)
        print(tag, "; displacement at the start (rows, columns): error, likeness of the left-out states"); [print(f"   {dr}, {dc}: {e:.1f}, {l:.3f}") for e, l, dr, dc in q[:4]]; print(f"   two free layers: {t[0].mean():.1f}, {np.median(t[1]):.3f}", flush=True)
        if tag == "copy in use": dr, dc = q[0][2:]
    (P, n, s), (P2, _, _) = fit(A, dr, dc, np.arange(N)), fit(C, dr, dc, np.arange(N)); ok = n >= 40; print("cells read:", ok.sum(), "; the two copies alike", [round(cells.like(P[ok][:, c], P2[ok][:, c]), 3) for c in range(3)]); g = ok.reshape(W, W); r, c = np.flatnonzero(g.any(1)), np.flatnonzero(g.any(0)); box = slice(r[0], r[-1] + 1), slice(c[0], c[-1] + 1)
    print("size", g[box].shape, "; still window begins at row, column", int(r0.min() - dr - r[0]), int(c0.min() - dc - c[0])); np.savez(S / "one.npz", P=P.reshape(W, W, 3)[box], P2=P2.reshape(W, W, 3)[box], ok=g[box])
