"""FOND: how much of its distance from the resting colour a pixel of the lines keeps from one row to the next. One number, fitted on columns 1 to 100. Run from the project folder: python3 analysis/fond-page/lines/down3.py   needs numpy"""
import sys, numpy as np; sys.path.insert(0, "analysis/mnat-repo/solids")
from fond_load import colours
P = colours().reshape(228, 200, 3); D = {}
for name, i, j, k in (("red and green", 0, 1, 2), ("green and blue", 1, 2, 0), ("red and blue", 0, 2, 1)):
    on = (P[..., i] >= 12) & (P[..., j] >= 12) & (P[..., k] < 8); A = np.where(on, np.degrees(np.arctan2(P[..., j], P[..., i])), np.nan); d = np.full(A.shape, np.nan)
    for c in range(200):
        v = A[100:, c]; v = v[np.isfinite(v)]
        if len(v) >= 30 and np.subtract(*np.percentile(v, [75, 25])) <= 4: d[:, c] = A[:, c] - np.median(v)
    D[name] = d
def pairs(d, up, l, r):
    e = d[::-1] if up else d; a, b = e[:-1, l:r], e[1:, l:r]; q = np.isfinite(a) & np.isfinite(b) & (np.abs(a) >= 3) & (np.abs(a) <= 30) & (np.abs(b) <= 35); return a[q], b[q]
for up in (False, True):
    x, y = pairs(D["red and green"], up, 0, 100); a = (x @ y) / (x @ x); print("\nupwards" if up else "downwards", "share kept %.2f, fitted on %d pixels of red and green, columns 1 to 100" % (a, len(x)))
    for name, l in (("red and green", 100), ("green and blue", 0), ("red and blue", 0)):
        x, y = pairs(D[name], up, l, 200); 
        if len(x) > 9: print("  %-15s columns %3d to 200, %4d pixels: median error, with the share %.2f degrees, as the pixel before %.2f, at rest %.2f" % (name, l + 1, len(x), np.median(np.abs(a * x - y)), np.median(np.abs(x - y)), np.median(np.abs(y))))
b = np.abs(D["red and green"])
print("\nmedian distance from rest, red and green, by row:", " ".join("%d-%d: %.1f" % (r + 1, r + 5, np.nanmedian(b[r:r + 5])) for r in (0, 5, 10, 15, 20, 25, 30, 35, 40, 100, 200)))
W = (P >= 8).all(2); print("share of pixels with all three numbers, by row:", " ".join("%d-%d: %.2f" % (r + 1, r + 5, W[r:r + 5].mean()) for r in (0, 5, 10, 15, 20, 25, 30, 40, 100, 200)))
odd = [r for r in range(1, 228)]; print("columns that keep their pattern of numbers switched on, from one row to the next: rows 1-10 %.2f, 11-30 %.2f, 31-228 %.2f" % tuple((((P[a + 1:b] >= 8) == (P[a:b - 1] >= 8)).all(2)).mean() for a, b in ((0, 10), (10, 30), (30, 228))))
