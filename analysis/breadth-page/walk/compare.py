"""The hidden picture of breadth_shape.py against the fuller reading.   python3 analysis/breadth-page/walk/compare.py breadth-hues.ppm      from the project folder"""
import sys, numpy as np; from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert("RGB"))[::4].astype(int); paint = [[12, 12, 12], [225, 60, 55], [60, 185, 80], [225, 205, 60], [75, 105, 235], [205, 80, 205], [70, 200, 215]]
F = np.argmin([abs(a - p).sum(2) for p in paint], 0); H = np.load("analysis/breadth-hidden/source-hues.npz")["H"].astype(int); G = np.array([1, 3, 2, 6, 4, 5, 7, 0])[H]; both = (F > 0) & (G > 0)
print("pixels with a hue here %.3f; read in the fuller reading %.3f, with a hue %.3f" % ((F > 0).mean(), (G > 0).mean(), ((G > 0) & (G < 7)).mean())); print("read in both: %d; the same %.4f; where both give a hue %.4f; a hue here, unchanged there %.4f" % (both.sum(), (F == G)[both].mean(), (F == G)[both & (G < 7)].mean(), (G == 7)[both].mean()))
