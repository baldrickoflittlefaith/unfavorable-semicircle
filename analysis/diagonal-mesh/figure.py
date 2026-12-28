"""Figure.   WORK=... PYTHON -B analysis/diagonal-mesh/figure.py   (after partners.py and blocks.py)"""
import os, sys, numpy as np; sys.path[:0] = ["analysis/shorter-pages", "analysis/diagonal-mesh"]; import kit; from kit import *; from partners import pairs
W = os.environ["WORK"]; D = "analysis/diagonal-mesh/"; assert not os.path.exists(D + "two-passes.png"); kit.O = D; F = 2613
X = np.load(f"{W}/yuv-diagonal.npy").reshape(-1, 3, 3); _, g, i, l, ((x, y), _) = pairs(X); a, b = g[x], g[y]; k = b - a > 60; a, b = a[k], b[k]; im, d = sheet(1500)
words(d, 30, 50, "Triangles far apart in the list that share a side", n=36); x0, y0, w, h = 150, 90, 800, 640; PX = lambda s: x0 + s / 14700 * w; PY = lambda s: y0 + h - s / 14700 * h
d.rectangle([x0, y0, x0 + w, y0 + h], outline="#3a3a38", width=2)
for p, q in zip(a, b): c = ORANGE if p < F <= q else BLUE; d.ellipse([PX(p) - 3, PY(q) - 3, PX(p) + 3, PY(q) + 3], fill=c)
d.line([PX(F), y0, PX(F), y0 + h], fill=DIM, width=2)
for v in (0, 5000, 10000): words(d, x0 - 12, PY(v) + 12, f"{v:,}", DIM, 32, "rs"); words(d, PX(v), y0 + h + 42, f"{v:,}", DIM, 32, "ms")
words(d, 640, 700, "all others", BLUE, 34); words(d, 400, 640, "first 2,613 with the rest", ORANGE, 34); words(d, 550, 830, "place of the earlier triangle; upward, of the later one", DIM, 32, "ms")
words(d, 30, 930, "Partner sides for each side sent, less chance", n=36); R = [("DIAGONAL", .625, ORANGE), ("All triangles, irregular", .676, BLUE), ("All triangles, split squares", .619, BLUE), ("Squares, any corner left out", .234, DIM), ("Squares, same corner left out", -.053, DIM)]
for j, (n, v, c) in enumerate(R): yy = 970 + j * 86; words(d, 30, yy + 44, n, INK, 34); x1 = 560; e = x1 + v * 500; d.rectangle([min(x1, e), yy + 10, max(x1, e), yy + 58], fill=c); words(d, max(x1, e) + 14, yy + 46, f"{v:.2f}".replace("-", "\u2212"), INK, 34)
words(d, 30, 1450, "Blue and gray: lists made by this project, after the same video", DIM, 32); save(im, "two-passes.png")
