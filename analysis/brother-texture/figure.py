"""The best score of every texture with BROTHER, with the cut-up BROTHERs, and of our own controls. python -B -I figure.py A.tsv CONTROLS.tsv scores.png"""
import sys, collections; import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fa, fc, out = sys.argv[1:4]; R = collections.defaultdict(list); C = collections.defaultdict(list)
for l in open(fa): l = l.split("\t"); R["b" if l[1] == "0" else "c"].append(float(l[2]))
for l in open(fc):
    l = l.split("\t")
    if l[3] == "1" and l[0] != "resized": C[l[0]].append(float(l[4]))
line = max(R["c"]); plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 25, "text.color": "#e8e8e4", "axes.labelcolor": "#c3c2b7", "xtick.color": "#c3c2b7"})
f, ax = plt.subplots(figsize=(10, 8.2), dpi=100, facecolor="#0c0c0c"); ax.set_facecolor("#0c0c0c"); rng = np.random.default_rng(0)
rows = [("BROTHER, %d textures" % len(R["b"]), R["b"], "#3987e5"), ("Cut-up BROTHERs, the same", R["c"], "#8a8a84"), ("Our copies, plain", C["plain"], "#d95926"), ("Our copies, two in one", C["layered"], "#199e70")]
for i, (n, v, c) in enumerate(rows):
    y = 3 - i; big = len(v) > 100; ax.scatter(v, y - .12 + rng.uniform(-.14, .14, len(v)), s=9 if big else 90, color=c, alpha=.6 if big else 1, linewidths=0 if big else 1.5, edgecolors="#0c0c0c"); ax.text(4.6, y + .2, n, va="center", zorder=5, bbox=dict(facecolor="#0c0c0c", edgecolor="none", pad=3))
ax.axvline(line, color="#e8e8e4", lw=2, zorder=1, ymin=0, ymax=.9); ax.text(line * 1.06, 3.5, "strongest by luck, %.1f" % line, va="center", ha="left")
ax.set_xscale("log"); ax.set_xlim(4.4, 480); ax.set_ylim(-.45, 3.75); ax.set_yticks([]); ax.set_xticks([5, 10, 20, 50, 100, 200, 400]); ax.set_xticklabels(["5", "10", "20", "50", "100", "200", "400"]); ax.minorticks_off(); ax.set_xlabel("Best score (1 = usual luck at one place)")
[s.set_visible(False) for k, s in ax.spines.items() if k != "bottom"]; ax.spines["bottom"].set_color("#55554f"); f.tight_layout(); f.savefig(out, facecolor="#0c0c0c")
