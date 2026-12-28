"""models.png: PER and what each family calculates for its left-out pixels; below, how the made pictures were classed.   nice PY -B figure.py setA.npz setA-fits.npz setC.npz setC-fits.npz"""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path; from models import *
a, fa, c, fc = (np.load(p) for p in sys.argv[1:5]); y = a["per"]; E, S = fa["E"][-1], fa["S"][-1]; P = parts(); F = list(FAMILY)
plt.rcParams.update({"text.color": "#ddd", "axes.edgecolor": "#666", "xtick.color": "#ccc", "ytick.color": "#ccc", "font.size": 11})
f = plt.figure(figsize=(14, 7.4), facecolor="#0c0c0c", layout="constrained"); g = f.add_gridspec(2, 1, height_ratios=[1, 1.35]); t = g[0].subgridspec(1, 6); b = g[1].subgridspec(1, 2)
LAB = {"GRADIENT": "gradient noise", "VALUE": "value noise", "BILINEAR": "straight lines", "BICUBIC": "bicubic", "COSINES": "cosines"}
for k, n in enumerate([None] + F):
    ax = f.add_subplot(t[k]); z = y
    if n: j = min((NAMES.index(m) for m in FAMILY[n]), key=lambda i: E[i]); s = S[j]; z = y - left_out(basis(NAMES[j], *s), P) @ y
    ax.imshow(z.reshape(16, 16), cmap="gray", vmin=85, vmax=240); ax.set_xticks([]); ax.set_yticks([]); ax.set_title("PER, brightness" if not n else "%s\nerror %.2f levels" % (LAB[n], E[j]), fontsize=11)
KN = {"one octave": "gradient, one octave", "octaves": "gradient, 2 to 4 octaves", "slice": "gradient, slice of 3D", "value": "value noise", "bilinear": "straight lines", "bicubic": "bicubic", "cosines": "cosines", "photo": "photographs"}
for k, (Z, Q, l) in enumerate(((a, fa, "made pictures, grids of 4 to 8 pixels"), (c, fc, "made pictures, grids of 8 to 16 pixels, as smooth as PER"))):
    best = families(Q["E"][:-1]).argmin(1); K = Z["kind"]; M = np.array([[100 * np.mean(best[K == q] == i) for i in range(5)] for q in KN]); ax = f.add_subplot(b[k]); ax.imshow(M, cmap="Blues_r", vmin=0, vmax=130, aspect="auto"); ax.set_xticks(range(5), [LAB[n].replace(" ", "\n") for n in F]); ax.set_yticks(range(8), KN.values() if k == 0 else [""] * 8); ax.set_title(l, fontsize=11); ax.xaxis.set_ticks_position("bottom")
    for i in range(8):
        for j in range(5): ax.text(j, i, "%.0f%%" % M[i, j], ha="center", va="center", color="#0c0c0c" if M[i, j] > 70 else "#eee")
f.savefig(Path(__file__).resolve().parent / "models.png", dpi=100, facecolor="#0c0c0c")
