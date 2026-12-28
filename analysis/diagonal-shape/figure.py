"""The figure: DIAGONAL as points and as triangles from three sides, one group of neighbours enlarged, and the counts of check 2d."""
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.collections import PolyCollection; from common import *
P = rgb(np.load(f"{W}/colours.npy")).reshape(-1, 3, 3); C = np.clip(P / 255 * 1.5, 0, 1); BG, FG, DIM = "#0c0c0c", "#d8d8d8", "#8a8a8a"
plt.rcParams.update({"font.size": 11, "text.color": FG, "axes.labelcolor": DIM, "xtick.color": DIM, "ytick.color": DIM, "axes.edgecolor": "#444"})
f = plt.figure(figsize=(13, 12), facecolor=BG); g = f.add_gridspec(3, 3, height_ratios=[1, 1, .75], hspace=.24, wspace=.2, left=.06, right=.98, top=.96, bottom=.05); N = ("red", "green", "blue")
for j, (x, y, z) in enumerate(((0, 1, 2), (0, 2, 1), (1, 2, 0))):
    for r in (0, 1):
        a = f.add_subplot(g[r, j], facecolor=BG); o = np.argsort(P[:, :, z].mean(1))
        if r == 0: q = P[o].reshape(-1, 3); a.scatter(q[:, x], q[:, y], s=1.2, c=C[o].reshape(-1, 3), lw=0)
        else: a.add_collection(PolyCollection(P[o][:, :, [x, y]], facecolors=C[o].mean(1), edgecolors=C[o].mean(1), linewidths=.3))
        a.set_xlim(P[..., x].min() - 4, P[..., x].max() + 4); a.set_ylim(P[..., y].min() - 4, P[..., y].max() + 4); a.set_aspect("equal"); a.set_xlabel(N[x]); a.set_ylabel(N[y]); a.set_title(("44,100 points" if r == 0 else "14,700 triangles") + f", seen along {N[z]}", color=FG, fontsize=11)
        for s in ("top", "right"): a.spines[s].set_visible(False)
a = f.add_subplot(g[2, 0], facecolor=BG); col = ("#e0b040", "#5fa8d3", "#d9705f")
for t, k in zip((208, 209), col):
    q = P[t][:, [1, 2]]; m = q.mean(0); s = m + (q - m) * .93
    a.fill(*s.T, color=k, alpha=.18, lw=0); a.text(*m, str(t), color=k, ha="center", va="center")
    for i in range(3): a.annotate("", s[(i + 1) % 3], s[i], arrowprops=dict(arrowstyle="-|>", color=k, lw=1.6, shrinkA=0, shrinkB=0))
q = P[[208, 209]].reshape(-1, 3)[:, [1, 2]]; a.set_xlim(q[:, 0].min() - 1, q[:, 0].max() + 1); a.set_ylim(q[:, 1].min() - 1, q[:, 1].max() + 1); a.set_aspect("equal"); a.set_xlabel("green"); a.set_ylabel("blue"); a.set_title("Triangles 208 and 209, which share an edge", color=FG, fontsize=11)
b = f.add_subplot(g[2, 1:], facecolor=BG); D = (("DIAGONAL", 56, 9), ("counted from frame 1", 25, 47), ("counted from frame 2", 41, 45), ("corners swapped, color alike", 451, 489), ("half of them turned around", 35, 30), ("CULLET (known triangles)", 1249, 302))
for i, (n, o, s) in enumerate(D): b.barh(-i, o / (o + s), .55, color="#e0b040" if i in (0, 5) else "#6a6a6a"); b.text(o / (o + s) + .012, -i, f"{o:,} of {o + s:,}", va="center", color=FG, bbox=dict(facecolor=BG, edgecolor="none", pad=1.5))
b.axvline(.5, color=DIM, ls="--", lw=1, zorder=0); b.text(.505, .62, "chance", color=DIM, va="center"); b.set_yticks([-i for i in range(6)], [n for n, *_ in D], color=FG); b.set_ylim(-5.5, .85); b.set_xlim(0, 1); b.set_xticks([0, .25, .5, .75, 1], ["0", "25%", "50%", "75%", "100%"]); b.set_title("Shared edges that run in opposite directions", color=FG, fontsize=11); p = b.get_position(); b.set_position([p.x0 + .13, p.y0, p.width - .13, p.height])
for q in (a, b): [q.spines[s].set_visible(False) for s in ("top", "right")]
f.savefig("analysis/diagonal-shape/diagonal-triangles.png", dpi=110, facecolor=BG)
