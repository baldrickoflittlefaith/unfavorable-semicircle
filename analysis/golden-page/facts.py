"""Every count on the GOLDEN page that can be made from the picture. From the project folder (numpy, Pillow; under 10 seconds):
   nice python3 -B analysis/golden-page/facts.py > analysis/golden-page/facts.txt
V = the frame colours of the video (viewer/composites/one-offs/golden.rgb), P = the picture posted in 2022.
Rows and columns are counted from 0. "second" = odd row and odd column (one pixel in four), "first" = the other three."""
import numpy as np
from PIL import Image
V = np.fromfile("viewer/composites/one-offs/golden.rgb", np.uint8).reshape(-1, 3); print("frames", len(V), "| square root", len(V) ** .5)
V = V.reshape(769, 769, 3).astype(int); P = np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB")).astype(int)
d = abs(V - P).max(2); q = d > 20; y, x = np.nonzero(q)
print("video against 2022: identical", int((d == 0).sum()), "| over 20 levels", int(q.sum()), "in rows", y.min(), "to", y.max(), "columns", x.min(), "to", x.max(), "| largest difference elsewhere", int(d[~q].max()), "| mean elsewhere %.2f" % d[~q].mean())
b = V.max(2) <= 20; print("black (all three colours 20 or less) %.1f%%" % (100 * b.mean()))
for n, a in (("empty rows", b.all(1)), ("empty columns, rows 0-385", b[:386].all(0)), ("empty columns, rows 386-672", b[386:673].all(0)), ("empty columns, rows 676-768", b[676:].all(0))): print(n, np.flatnonzero(a).tolist())
Y, X = np.mgrid[:769, :769]; S = (Y % 2 == 1) & (X % 2 == 1)
BOX = {"top left": (0, 376, 0, 384), "top right": (0, 368, 386, 769), "bottom left": (386, 674, 0, 384), "bottom right, rows 386-559": (386, 560, 386, 769), "bottom right, rows 560-673": (560, 674, 386, 769), "strip": (676, 769, 0, 769)}
print("\nshare of pixels (%) in second | first. lit = a colour over 20; 128 and 255 = at least one colour at that value (within 0 in P, within 16 and 24 in V); same colour = a lit pixel equal (within 24) to the one two to its right, and to the one beside it")
for n, (t, e, l, r) in BOX.items():
    for w, A in (("P", P), ("V", V)):
        a, s = A[t:e, l:r], S[t:e, l:r]; h, k = (0, 0) if w == "P" else (16, 24)
        f = lambda m: "%5.2f | %5.2f" % (100 * m[s].mean(), 100 * m[~s].mean())
        print(f"{n:27} {w} pixels {s.sum()} | {(~s).sum()}  lit {f(a.max(2) > 20)}   128: {f((abs(a - 128) <= h).any(2))}   255: {f((a >= 255 - k).any(2))}")
print("\nbottom right, red within 16 of 128 in the video, by 10 rows: second | first (%)")
R = abs(V[..., 0] - 128) <= 16
for t in range(520, 620, 10): a, s = R[t:t + 10, 386:769], S[t:t + 10, 386:769]; print(f"  rows {t}-{t + 9}: {100 * a[s].mean():5.2f} | {100 * a[~s].mean():5.2f}")
print("single odd rows 545-575, number of dark red dots in second:", {int(r): int((R[r, 387::2]).sum()) for r in range(545, 577, 2)})
print("\nmixed colours in P, second | first: pixels")
for n, (t, e, l, r) in list(BOX.items())[:5]:
    a, s = P[t:e, l:r], S[t:e, l:r]
    for c in ((128, 0, 0), (0, 0, 0), (128, 255, 128), (0, 255, 0), (255, 255, 128), (255, 255, 0)): m = (a == c).all(2); print(f"  {n:27} {c}: {int(m[s].sum())} | {int(m[~s].sum())}")
print("\ntop left: where the second picture keeps a value of 128 (P), by 47 rows, and by 48 columns:")
m = (P[:376, :384] == 128).any(2) & S[:376, :384]; print("  pixels", int(m.sum()), "rows", m.reshape(8, 47, 384).sum((1, 2)).tolist(), "columns", m.reshape(376, 8, 48).sum((0, 2)).tolist())
u, n = np.unique(P[:376, :384][m], axis=0, return_counts=True); o = np.argsort(-n)[:6]; print("  commonest colours", [(u[i].tolist(), int(n[i])) for i in o])
