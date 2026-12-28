"""The best overlap found for each body, from compare-third.txt, compare-absent.txt and fond.txt. python3 -B figure.py"""
import re, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
D = "analysis/fond-objects/"; R = [l.rstrip("\n").split("\t") for f in ("compare-third.txt", "compare-absent.txt") for l in open(D + f)]
stay = ("penguin", "wingnut", "cat"); absent = {l.split("\t")[1] for l in open(D + "compare-absent.txt")}
held = [float(r[4]) for r in R if r[0] == "held"]; arms = [float(r[4]) for r in R if r[0] == "arms"]; other = [float(r[4]) for r in R if r[0] == "other" and (r[1] in absent or r[1].startswith(stay))]
f = float(re.search(r"^   (0\.\d+)", open(D + "fond.txt").read(), re.M).group(1)); assert len(held) == 20 and len(arms) == 10 and len(other) == 10, (len(held), len(arms), len(other))
INK, DIM, OR, BL = "#e8e8e4", "#9a9a96", "#ff8a3d", "#6db3f2"
fig, ax = plt.subplots(figsize=(10, 5.2), facecolor="#0c0c0c"); ax.set_facecolor("#0c0c0c"); rows = [("20 objects of the collection", held, BL), ("10 other models, not in it", other, DIM), ("10 bodies with flat arms,\nmade here, not in it", arms, DIM), ("FOND", [f], OR)]
for i, (t, v, c) in enumerate(rows):
    y = -i + np.array([((k * 7) % 5 - 2) * .07 for k in range(len(v))]) * (len(v) > 1); ax.scatter(v, y, s=110 if len(v) > 1 else 190, color=c, edgecolor="#0c0c0c", linewidth=1.2, zorder=3)
ax.annotate(f"{f:.2f}", (f, -3), (14, -6), textcoords="offset points", color=INK, fontsize=16); ax.axvline(.7, color=DIM, lw=1, ls=(0, (4, 4))); ax.text(.705, .52, "least overlap for a match", color=DIM, fontsize=13)
ax.set_yticks([0, -1, -2, -3], [r[0] for r in rows], fontsize=15, color=INK); ax.set_ylim(-3.6, .8); ax.set_xlim(.3, 1); ax.tick_params(colors=INK, length=0, labelsize=15); ax.grid(axis="x", color="#2a2a2a", lw=1); [s.set_visible(False) for s in ax.spines.values()]
ax.set_xlabel("Overlap with the best object of the collection (1 = same body)", color=INK, fontsize=15); fig.tight_layout(); fig.savefig(D + "fond-objects.png", dpi=100, facecolor="#0c0c0c"); print(sorted(held)[0], np.median(held), sorted(other), sorted(arms), f)
