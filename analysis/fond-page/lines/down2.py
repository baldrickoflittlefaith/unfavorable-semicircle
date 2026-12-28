"""FOND: the rule of down.py, with its numbers unchanged, on the pixels of two other pairs of colours. Marks in CHECKS.txt, 3. Run from the project folder: python3 analysis/fond-page/lines/down2.py   needs numpy"""
import sys, numpy as np; sys.path.insert(0, "analysis/mnat-repo/solids"); sys.path.insert(0, "analysis/fond-page/lines")
from down import P, cases, D
def fit(E): X, y = cases(E, 0, 100); return np.linalg.lstsq(X, y, rcond=None)[0]
W = [fit(D), fit(D[::-1])]; print()
for name, i, j, k in (("green and blue", 1, 2, 0), ("red and blue", 0, 2, 1)):
    on = (P[..., i] >= 12) & (P[..., j] >= 12) & (P[..., k] < 8); A = np.where(on, np.degrees(np.arctan2(P[..., j], P[..., i])), np.nan); d = np.full(A.shape, np.nan); used = 0
    for c in range(200):
        v = A[100:, c]; v = v[np.isfinite(v)]
        if len(v) >= 30 and np.subtract(*np.percentile(v, [75, 25])) <= 4: d[:, c] = A[:, c] - np.median(v); used += 1
    out = []
    for w, E in zip(W, (d, d[::-1])):
        Z, t = cases(E, 0, 200); out.append((len(t), np.median(np.abs(Z @ w - t)), np.median(np.abs(Z[:, 0] - t)), np.median(np.abs(t))))
    print("%-15s %d columns | downwards %d pixels: model %.2f, as the pixel above %.2f, at rest %.2f | upwards %d pixels: model %.2f, as the pixel above %.2f, at rest %.2f" % (name, used, *out[0], *out[1]))
