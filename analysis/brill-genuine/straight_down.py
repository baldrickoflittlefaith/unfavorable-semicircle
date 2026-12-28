"""A rival not covered by the other programs: public rows copied straight down (same columns), in blocks.  python3 -B analysis/brill-genuine/straight_down.py > analysis/brill-genuine/straight_down.txt
Marks, written before the run: (1) the forgery keeps the column rhythm in place but not the row rhythm in place in all four parts of 210 rows; (2) in the copy both are in place (within 45 degrees) in all four parts;
(3) no block of 10 rows below row 160 agrees with any block above, at any of the columns' own places, better than 0.5 in brightness (a copied block would give over 0.9 even after JPEG)."""
import numpy as np, io
from PIL import Image
im = Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB"); A = np.asarray(im).astype(float).max(2); FC, FR = 0.2267, 1 / 4.419; rng = np.random.default_rng(3)
def z(rate, f, first):
    v = rate - np.convolve(np.pad(rate, 9, "reflect"), np.ones(19) / 19, "valid"); s = (v * np.exp(-2j * np.pi * f * (np.arange(len(v)) + first))).sum(); return abs(s) / np.sqrt((v ** 2).sum()), np.degrees(np.angle(s))
def both(a, r0, r1): d = a[r0:r1]; return z((np.abs(np.diff(d, axis=1)) > 20).mean(0), FC, 0), z((np.abs(np.diff(d, axis=0)) > 20).mean(1), FR, r0)
turn = lambda a, b: abs((a - b + 180) % 360 - 180)
top = both(A, 0, 160); print("copy, rows 0-159: columns strength %.1f at %.0f degrees, rows %.1f at %.0f" % (*top[0], *top[1]))
def show(name, a):
    for r in range(160, 1000, 210): c, w = both(a, r, r + 210); print("%-34s rows %d-%d: columns %.1f, off by %3.0f | rows %.1f, off by %3.0f" % (name, r, r + 209, c[0], turn(c[1], top[0][1]), w[0], turn(w[1], top[1][1])))
show("copy of 2022", A)
P = np.asarray(im).copy()
for size in (20, 53, 160):
    F = P.copy()
    for r in range(160, 1000, size):
        n = min(size, 1000 - r); k = rng.integers(0, 160 - n + 1); F[r:r + n] = P[k:k + n]
    b = io.BytesIO(); Image.fromarray(F).save(b, "JPEG", quality=85, subsampling=2); show("public rows copied down, by %d" % size, np.asarray(Image.open(b).convert("RGB")).astype(float).max(2))
def n(x): x = x - x.mean(); return x / np.linalg.norm(x)
U = np.stack([n(A[r:r + 10].ravel()) for r in range(0, 151)]); best = np.array([(U @ n(A[r:r + 10].ravel())).max() for r in range(160, 991)]); print("blocks of 10 rows below against all above, same columns: highest agreement %.3f, middle %.3f" % (best.max(), np.median(best)))
