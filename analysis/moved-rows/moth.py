"""MOTH's chart, 99 x 99: a shift of one pixel would change red by 1.9 and blue by 1.7 levels along a whole row, green by 2.0 down a whole column.
PY -B analysis/moved-rows/moth.py > .../moth.txt      (reads the chart made by analysis/moth-page/walk/chart.py)"""
import numpy as np; from PIL import Image
c = np.asarray(Image.open("analysis/moth-page/walk/chart.png").convert("RGB")).astype(float)[4::8, 4::8]; i, j = np.mgrid[:99, :99]; A = np.stack([i.ravel() * 0 + 1., i.ravel(), j.ravel()], 1); b = np.linalg.lstsq(A, c.reshape(-1, 3), rcond=None)[0]; e = c - (A @ b).reshape(99, 99, 3)
print("change in a column's step, red green blue:", b[2].round(3), "; in a row's step:", b[1].round(3)); s = -(e.mean(1) @ b[2]) / (b[2] @ b[2]); t = -(e.mean(0) @ b[1]) / (b[1] @ b[1]); m = np.abs(e).max()
print("shift of each row that its colours allow, in pixels: largest %.2f, middle %.2f; of each column: largest %.2f, middle %.2f; largest rest in one square %.1f levels" % (abs(s).max(), np.median(abs(s)), abs(t).max(), np.median(abs(t)), m))
