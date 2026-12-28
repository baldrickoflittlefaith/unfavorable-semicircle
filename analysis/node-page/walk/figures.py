"""The drawings of NODE's page, from node-699.png, which check.py compares with the video.   nice PYTHON -B analysis/node-page/walk/figures.py     (project folder; numpy, scipy, matplotlib, PIL)"""
import sys
import numpy as np
from PIL import Image
sys.path[:0] = ["analysis/shorter-pages"]
import kit; from kit import *; kit.O = "analysis/node-page/walk/"
P = np.asarray(Image.open("analysis/widths-and-delock/pictures/node-699.png").convert("RGB"))
# 1. the parts, on a smoothed copy
z = 1000 / 699; h = int(299 * z); im, d = sheet(h); put(im, mean(P, 1.6), 0, 0, 1000, h, True)
for n, (r0, r1, c0, c1), at in ((1, (0, 4, 0, 36), (76, 19)), (2, (15, 58, 9, 52), (76, 56)), (3, (0, 104, 172, 270), (221, 52)), (4, (105, 193, 512, 583), (548, 150)), (5, (193, 261, 498, 584), (541, 228)), (6, (261, 299, 0, 699), (350, 280))):
    d.rectangle([c0 * z, r0 * z, c1 * z - 1, min(r1 * z, h) - 1], outline="#ffffff", width=4); x, y = at[0] * z, at[1] * z; d.ellipse([x - 25, y - 25, x + 25, y + 25], fill=BG, outline="#ffffff", width=3); d.text((x, y), str(n), font=font(36), fill=INK, anchor="mm")
save(im, "parts.png")
# 2. the marks
q = 25; im, d = sheet(330); x0, y0 = 12, 74; put(im, P[:6, :39], x0, y0, 39 * q, 6 * q)
for k in range(4):
    X = x0 + (9 * k + 4) * q; words(d, X, 52, "help"[k], INK, 42, "ms"); words(d, X, 276, "song"[k], INK, 42, "ms")
    for y in (62, 236): d.line([x0 + 9 * k * q + 4, y, x0 + (9 * k + 8) * q - 4, y], fill=ORANGE, width=4)
words(d, 12, 318, "letters of row 1 above, of row 4 below", DIM, 34); save(im, "marks.png")
# 3. the edges of part 5 and of the band, unsmoothed: rows 180 to 299, columns 470 to 669
s = 5; r0, r1, c0, c1 = 179, 299, 469, 669; im, d = sheet((r1 - r0) * s + 56); put(im, P[r0:r1, c0:c1], 0, 56, (c1 - c0) * s, (r1 - r0) * s)
X = lambda c: (c - c0) * s; Y = lambda r: 56 + (r - r0) * s
words(d, (X(498) + X(584)) / 2, 42, "part 5", ORANGE, 36, "ms"); words(d, 12, 42, "arrows: row 261", n=34)
for c in (498, 584): d.line([X(c), 44, X(c), 62], fill=ORANGE, width=5)

for x0, x1 in ((X(c0) + 4, X(c0) + 76), (X(c1) - 4, X(c1) - 76)): d.rectangle([min(x0, x1) - 4, Y(261) - 20, max(x0, x1) + 10, Y(261) + 20], fill=BG); arrow(d, x0, Y(261), x1, Y(261), w=9)
save(im, "edges.png")
# 4. the two striped rectangles, same scale
H = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3)[:, np.arange(750) % 15 != 8]; s = 3.2; im, d = sheet(475); w = int(152 * s)
put(im, P[2:112, 0:152], 14, 70, w, int(110 * s)); put(im, H[32:142, 25:177], 26 + w, 70, w, int(110 * s)); words(d, 14, 50, "NODE", n=36); words(d, 26 + w, 50, "HARVEST", n=36); words(d, 14, 463, "Each part: 152 × 110 pixels of the picture", DIM, 34); save(im, "rectangles.png")
