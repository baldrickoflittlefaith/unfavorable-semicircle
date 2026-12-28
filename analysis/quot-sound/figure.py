"""PYTHON -B figure.py QUOT.mkv OUT.png     The wave with one dot for each value and its character. Drawing by this project."""
import sys; Q, OUT = sys.argv[1:3]; sys.argv = ["x", Q, "", "", ""]
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quot_read import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
x, _ = hold_tops(undo_filter(load(Q))); v, txt, r, g = characters(x); B = "#0c0c0c"
fig, ax = plt.subplots(2, 1, figsize=(10, 8.4), facecolor=B)
for a, s, title in ((ax[0], 341, "3.41 s: lines that begin after a return"), (ax[1], 636, "6.36 s: lines that begin after a line feed")):
    a.set_facecolor(B); k = np.arange(s, s+28); t = np.arange((s-.5)*T, (s+27.5)*T).astype(int); a.plot(t/T, x[t]*128, color="#5b8fb0", lw=1.6); a.plot(k, v[k], "o", color="#f2b35d", ms=7)
    for i in k: a.annotate({"\n": "LF", "\r": "CR", " ": "space"}.get(txt[i], txt[i]), (i, v[i]), xytext=(0, 11 if v[i] > 60 else -20), textcoords="offset points", ha="center", color="#f4f0e8", fontsize=11 if txt[i] in "\n\r " else 15)
    for y, n in ((10, "10"), (13, ""), (32, "32"), (97, "97"), (116, "116"), (128, "128")): a.axhline(y, color="#333", lw=.8, zorder=0)
    a.set_yticks([10, 32, 69, 97, 116, 128]); a.set_ylim(-14, 140); a.set_xticks([]); a.tick_params(colors="#bbb", labelsize=12); a.set_title(title, color="#ddd", fontsize=14, loc="left"); [q.set_visible(False) for q in a.spines.values()]
fig.tight_layout(); fig.savefig(OUT, facecolor=B, dpi=140)
