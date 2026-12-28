"""The figure: distances between places of a group, from the saved results.   nice PYTHON -B analysis/slim-order/figure.py"""
import re, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
D = "analysis/slim-order/"; cm = LinearSegmentedColormap.from_list("b", ["#f3f7fc", "#cde2fb", "#6da7ec", "#256abf"]); ink, soft = "#1f1f1e", "#5f5e5a"
def R(file, title):
    t = open(D + file).read().split("\n" + title + "\n")[1]; v = [float(x) for x in re.search(r"W, levels\^2\s+(.*)", t)[1].split()]; v = np.sqrt(np.clip(v, 0, None)); m = np.zeros((6, 6)); m[np.triu_indices(6, 1)] = v; return m + m.T
s = open(D + "threes.txt").read(); S = 100 * np.array(eval(re.search(r"SLIM 0, threes from frame 0: (\[\[.*?\]\])", s)[1]))
P = [("Made by us: one color, held", R("locus.txt", "OUR TEST HELD (one colour six times, encoded by us)")), ("STEM", R("locus.txt", "STEM")), ("LOCUS", R("hands.txt", "LOCUS, places 2 and 5 exchanged in the mirrored copies"))]
f, ax = plt.subplots(1, 4, figsize=(13.6, 4.3), dpi=130, facecolor="white", gridspec_kw=dict(width_ratios=[1, 1, 1, .92], wspace=.28)); plt.rcParams["font.family"] = "DejaVu Sans"
def draw(a, m, hi, fmt, skip):
    n = len(m); a.imshow(np.ma.masked_array(m, np.eye(n, dtype=bool) & skip), cmap=cm, vmin=0, vmax=hi)
    for i in range(n):
        for j in range(n):
            if not (skip and i == j): a.text(j, i, fmt % m[i, j], ha="center", va="center", fontsize=8.5, color="white" if m[i, j] > .72 * hi else ink)
    a.set_xticks(range(n), range(1, n + 1), color=soft); a.set_yticks(range(n), range(1, n + 1), color=soft); a.tick_params(length=0); [p.set_visible(False) for p in a.spines.values()]; a.set_xticks(np.arange(n + 1) - .5, minor=True); a.set_yticks(np.arange(n + 1) - .5, minor=True); a.grid(which="minor", color="white", lw=2); a.tick_params(which="minor", length=0)
for a, (t, m) in zip(ax, P):
    draw(a, m, .4, "%.2f", True); a.set_title(t, fontsize=11, color=ink, loc="left"); a.set_xlabel("frame of the six", color=soft, fontsize=9)
    if t[0] != "M": [a.add_patch(plt.Rectangle((x - .5, y - .5), 1, 1, fill=False, ec=ink, lw=1.8, zorder=9)) for x, y in ((3, 2), (2, 3), (5, 0), (0, 5))]
ax[0].set_ylabel("frame of the six", color=soft, fontsize=9); draw(ax[3], S, 3, "%.1f%%", False); ax[3].set_title("SLIM 0", fontsize=11, color=ink, loc="left"); ax[3].set_xlabel("frame of the next three", color=soft, fontsize=9); ax[3].set_ylabel("frame of a three", color=soft, fontsize=9)
f.text(.125, .86, "Distance between two frames of a group of six, in levels, across the plane of late arrival (outlined: pairs 3-4 and 1-6)", fontsize=10, color=ink); f.text(.74, .86, "Threes with equal points", fontsize=10, color=ink); f.savefig(D + "groups.png", bbox_inches="tight")
