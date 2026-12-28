"""FOND: does the colour of a pixel of the upright lines follow from the rows above? Marks in CHECKS.txt. Run from the project folder: python3 analysis/fond-page/lines/down.py   needs numpy"""
import sys, numpy as np; sys.path.insert(0, "analysis/mnat-repo/solids")
from fond_load import colours
P = colours().reshape(228, 200, 3); rg = (P[..., 0] >= 12) & (P[..., 1] >= 12) & (P[..., 2] < 8)
A = np.where(rg, np.degrees(np.arctan2(P[..., 1], P[..., 0])), np.nan); rest = np.nanmedian(A[60:, :100]); D = A - rest
print("pixels with red and green alone:", rg.sum(), " resting angle in columns 1 to 100: %.1f" % rest)
def cases(D, left, right):
    X, y = [], []
    for c in range(max(left, 2), min(right, 198)):
        for r in range(2, 228):
            v = [D[r - 1, c], D[r - 2, c], D[r - 1, c - 2] + D[r - 1, c + 2], D[r, c]]
            if np.isfinite(v).all() and 3 <= abs(v[0]) <= 30 and np.abs([D[r - 1, c - 2], D[r - 1, c + 2], v[1], v[3]]).max() <= 35: X.append(v[:3]); y.append(v[3])
    return np.array(X), np.array(y)
for name, E in (("downwards", D), ("upwards", D[::-1])):
    X, y = cases(E, 0, 100); w = np.linalg.lstsq(X, y, rcond=None)[0]; Z, t = cases(E, 100, 200)
    e = lambda q: np.median(np.abs(q - t)); rng = np.random.default_rng(0)
    print(f"{name:10s} fitted on {len(y)} pixels: a, b, e = {w.round(2)}; tested on {len(t)} pixels. Median error in degrees: model {e(Z @ w):.2f}, as the pixel above {e(Z[:, 0]):.2f}, at rest {e(0 * t):.2f}, model with rows exchanged {e((Z @ w)[rng.permutation(len(t))]):.2f}")
n = np.abs(D[100:]); print("noise: median distance from rest in rows 101 to 228, all columns: %.2f" % np.nanmedian(n))
