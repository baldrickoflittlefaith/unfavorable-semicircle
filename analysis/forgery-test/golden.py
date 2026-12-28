"""GOLDEN: what the posted version has that the video does not.  python3 -I golden.py YUVDIR"""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[2])
import sys, numpy as np
from PIL import Image
R = PROJECT + "/"; D = R + "sources/community-wiki/docs/"; S = sys.argv[1]
G = np.asarray(Image.open(D + "june_22_GOLDEN_version.png").convert("RGB")).astype(float); C = np.fromfile(R + "viewer/composites/one-offs/golden.rgb", np.uint8).reshape(769, 769, 3).astype(float); W = np.asarray(Image.open(D + "GOLDEN.png").convert("RGB")).astype(float)
d = abs(G - C).max(2); far = d > 25; print("pixels more than 25 levels apart", far.sum(), "rows", np.unique(np.nonzero(far)[0], return_counts=True), "columns", np.nonzero(far)[1].min(), np.nonzero(far)[1].max())
A, B = G[364:367, 384:], C[364:367, 384:]; mark = B.mean(2) > 15; ink = A.mean(2) > 8
print("rows 364-366, columns 384-768: pixels", mark.size, " marks in the video", mark.sum(), " marks with the posted version's green ink", (mark & (A[..., 1] > A[..., 0] + 15)).sum())
grn = (A[..., 1] > A[..., 0] + 15) & (A[..., 2] < 15); print("green in the posted version", grn.sum(), " of those black in the video", (grn & (B.max(2) < 8)).sum(), " neither mark nor green in the posted version", (~mark & ~grn).sum())
s = [int((W[364 + o:367 + o, 384:].max(2)[grn[: min(3, 768 - 364 - o)]] > 15).sum()) for o in (-1, 0, 1)]; print("the wiki's older copy: lit pixels where the green is (rows shifted -1, 0, +1)", s)
q = A[grn]; print("green shades: middle", np.median(q, 0), " lowest", q.min(0), "highest", q.max(0), " different", len(np.unique(q, axis=0)))
print("same green elsewhere in the posted picture (rows 360-370)", [(y, int(((G[y, 384:, 1] > G[y, 384:, 0] + 15) & (G[y, 384:, 2] < 15)).sum())) for y in range(355, 376)])
print("in the video's version        ", [(y, int(((C[y, 384:, 1] > C[y, 384:, 0] + 15) & (C[y, 384:, 2] < 15)).sum())) for y in range(355, 376)])
for y in range(360, 370): print(y, "video ", "".join("#" if v > 30 else "." if v < 8 else "+" for v in C[y, 384:484].mean(1)), "\n    posted", "".join("%x" % int(v // 16) if v > 7 else "." for v in G[y, 384:484].max(1)))
for n, X in (("posted", G), ("video", C)):
    k = X.reshape(-1, 3).astype(int); u, c = np.unique(k, axis=0, return_counts=True); o = np.argsort(-c)[:14]; print(n, "different colours", len(u), " commonest", [(tuple(map(int, u[j])), int(c[j])) for j in o])
# does the video's colour round-trip noise explain the cleaner colours?  the posted colour (128,0,0) as the video shows it
for col in ((128, 0, 0), (95, 96, 32), (192, 127, 64), (190, 192, 64)):
    m = (G == col).all(2); u, c = np.unique(C[m].astype(int), axis=0, return_counts=True); o = np.argsort(-c)[:5]; print("posted", col, m.sum(), "-> video", len(u), "colours,", [(tuple(map(int, u[j])), int(c[j])) for j in o])
print("agreement outside rows 364-366: within 8 levels", (d[np.r_[0:364, 367:769]] <= 8).mean().round(5), " largest", d[np.r_[0:364, 367:769]].max())
