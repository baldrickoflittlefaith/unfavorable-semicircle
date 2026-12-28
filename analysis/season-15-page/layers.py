"""One drawing for the wiki page on season 15: the one-bit layer of brightness in each of the five JPEGs, 128 x 128 blocks, and one of the two colour layers of the fourth.
Run from the project folder: nice python3 -B analysis/season-15-page/layers.py"""
import sys, numpy as np
sys.path.insert(0, "analysis/shorter-pages"); from kit import *
J = "analysis/season15/files/jpeg/"; R = np.load("analysis/season15/jpeg-recovery/results/raw_scans.npz")
def three(k):
    a = np.load(J + k + "_refine.npy"); return a.reshape(128, 128, -1)[..., 0]
P = [("1.  192733", three("caf5ccfe")), ("2.  958540", three("d7eb3980")), ("3.  86016", three("06c77a84")), ("4.  183263", R["a77b5c54"][..., 0]), ("5.  657683", R["425f50ca"][..., 0]), ("4., a color layer", R["a77b5c54"][..., 1])]
S = 470; im, d = sheet(3 * (S + 70) + 10)
for i, (t, a) in enumerate(P):
    x, y = 20 + (i % 2) * 490, 10 + (i // 2) * (S + 70); words(d, x, y + 42, t, ORANGE if i == 5 else INK, 38); put(im, (a > 0) * 235 + 12, x, y + 58, S, S); d.rectangle([x, y + 58, x + S - 1, y + 57 + S], outline="#555555", width=2)
im.save("analysis/season-15-page/layers.png", optimize=True); print([(t, a.shape, round(float((a > 0).mean()), 2)) for t, a in P])
