"""Number of DUAL's points at each level of blue, green and red.  From the project folder: nice PYTHON -B analysis/dual-page/v3/counts.py
Raw colours, two frames a point, smoothed over 1.5 levels as in analysis/dual-page/measure.py. Writes counts.png."""
import sys; sys.path[:0] = ["analysis/shorter-pages", "analysis/dual-page"]; import numpy as np, kit; from kit import *; from skin import points; from scipy.ndimage import gaussian_filter1d
P = points(); im, d = sheet(900); X = lambda v: 30 + v * 940 / 255
for r, (c, name, col, marks) in enumerate(((2, "Blue, front to back", BLUE, (15, 37, 58, 88)), (1, "Green, height", GREEN, (188,)), (0, "Red, across", "#ff6b5e", (72,)))):
    h = gaussian_filter1d(np.bincount(P[:, c].round().astype(int), minlength=256).astype(float), 1.5); y = 270 + r * 270; Y = lambda v: y - h[v] / h.max() * 165
    d.polygon([(X(0), y)] + [(X(v), Y(v)) for v in range(256)] + [(X(255), y)], fill=col); words(d, 970 if c == 2 else 30, y - 190, name, INK, 34, "rs" if c == 2 else "ls")
    for m in marks: words(d, X(m), Y(m) - 10, str(m), INK, 34, "ms")
for v in (0, 50, 100, 150, 200, 250): words(d, X(v), 850, str(v), DIM, 34, "ms"); d.line([X(v), 810, X(v), 822], fill=DIM, width=3)
words(d, 30, 890, "Level", DIM, 32); im.save("analysis/dual-page/v3/counts.png", optimize=True)
