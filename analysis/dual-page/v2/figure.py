"""cube-middle.png: DUAL in the cube of its order. From the project folder: nice PYTHON -B analysis/dual-page/v2/figure.py   (numbers: marks-dual.txt)"""
import sys; sys.path[:0] = ["analysis/shorter-pages", "analysis/dual-page"]
import numpy as np, kit; from kit import *; from skin import points; kit.O = "analysis/dual-page/v2/"
P = points(); M = np.array([124.3, 127.6]); side = 251.5; C = 760; x0, y0 = 120, 70; f = C / side
X = lambda r: x0 + C / 2 - (r - M[0]) * f; Y = lambda g: y0 + C / 2 - (g - M[1]) * f
im, d = sheet(1010); px = np.asarray(im).copy(); z = np.full(px.shape[:2], 999.); a, b = X(P[:, 0]).astype(int), Y(P[:, 1]).astype(int)
for i, j in np.ndindex(4, 4): np.minimum.at(z, (b + i, a + j), P[:, 2])
s = z < 999; px[s] = (np.array([215, 215, 210]) * (1.02 - z[s][:, None] / 150) * .75).clip(25, 255); im = Image.fromarray(px); d = ImageDraw.Draw(im)
d.rectangle([x0, y0, x0 + C, y0 + C], outline="#8a8a88", width=3); d.line([x0, Y(M[1]), x0 + C, Y(M[1])], fill=ORANGE, width=5); g = 132.1
for x in range(x0, x0 + C, 28): d.line([x, Y(g), x + 14, Y(g)], fill=BLUE, width=5)
lo = 13.7; d.rectangle([X(237.5), Y(22.6), X(11.1), Y(lo)], outline=ORANGE, width=4)
words(d, x0, 44, "The cube in which the list is sorted", INK, 36)
words(d, 20, 880, "Orange line: middle of the cube, at green 127.6", ORANGE, 36); words(d, 20, 928, "Blue line: middle of the object, at green 132.1", BLUE, 36); words(d, 20, 976, "Orange strip: height that is missing below, 9 levels", ORANGE, 36); save(im, "cube-middle.png")
