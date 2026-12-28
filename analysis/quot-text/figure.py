"""The figure: QUOT's values with the text laid under them.   PYTHON -B figure.py VIDEO EMPTYFOLDER OUT.png   (after layouts.py and rivals.py)"""
import sys; sys.dont_write_bytecode = True
OUT = sys.argv[3]
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from quot_text import S
d = np.load(S+"/study.npz"); x = d["x"]*128; s = str(d["s"]); BG = "#0c0c0c"; FG = "#d8d8d8"; HOT = "#ffb454"; DIM = "#7d7d7d"
plt.rcParams.update({"font.family": "DejaVu Sans Mono", "text.color": FG, "axes.labelcolor": FG, "xtick.color": FG, "ytick.color": FG})
fig, ax = plt.subplots(2, 1, figsize=(15, 8.4), facecolor=BG)
for a, j0, nm in ((ax[0], 411, "A return is seen"), (ax[1], 787, "A line feed is seen")):
    j1 = j0+15; t = np.arange(j0*480-240, j1*480-240); a.set_facecolor(BG); a.plot(t/480, x[t], color="#5fa8d3", lw=1.6); k = np.arange(j0, j1); a.plot(k, x[k*480], "o", color=HOT, ms=7)
    for j in k:
        up = x[j*480] > 60; a.vlines(j, -22, x[j*480], color="#333", lw=.8, zorder=0)
        for m in range(4):
            c = s[4*j+m]; lab = {"\r": "CR", "\n": "LF", " ": "␣"}.get(c, c); a.text(j-.75+.25*m, -31, lab, ha="center", va="center", color=HOT if m == 3 else DIM, fontsize=(15 if m == 3 else 13) if len(lab) == 1 else 9, fontweight="bold" if m == 3 else "normal")
    a.set_xlim(j0-1, j1-.5); a.set_ylim(-42, 136); a.set_yticks([10, 32, 68, 97, 116], ["10", "32", "68", "97", "116"]); a.set_xticks(k[::2], [f"{z/100:.2f} s" for z in k[::2]]); a.set_ylabel("Character code"); a.set_title(nm, loc="left", color=FG, fontsize=13); [q.set_color("#444") for q in a.spines.values()]
plt.tight_layout(); plt.savefig(OUT, dpi=100, facecolor=BG)
