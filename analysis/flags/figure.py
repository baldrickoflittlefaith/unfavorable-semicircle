"""The figure.   nice python3 -B analysis/flags/figure.py   (writes analysis/flags/fig-flags.png)
Places from lists.txt, "unaltered", chosen on the upper half: GOLDEN in DUAL, and the nearest places for HARVEST and NODE."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, "analysis/flags"); from rects import RH, RN, RG
C = "viewer/composites/"; rd = lambda n: np.fromfile(C + n, np.uint8).reshape(-1, 3)
import re
def best(g):
    l = [q for q in open("analysis/flags/lists.txt") if q.startswith(f"{g} || {g} || unaltered")][0].split(" || ")
    h = [re.match(r"(.+) (\d+) step ([-0-9.]+) col ([-0-9.]+) \| difference ([0-9.]+) held out ([0-9.]+)", q).groups() for q in l[4:6]]; return h[0]
def seq(n):
    if n == "DUAL": return np.concatenate([rd(f"series/dual-{i}.rgb") for i in range(10)])
    for p in (f"clips/{n}.rgb", f"one-offs/{n}.rgb", "series/" + n.lower().replace(" ", "-") + ".rgb"):
        try: return rd(p)
        except FileNotFoundError: pass
    raise SystemExit("no reader for " + n)
plt.rcParams.update({"text.color": "#e6e6e6", "axes.labelcolor": "#c0c0c0", "xtick.color": "#a0a0a0", "ytick.color": "#a0a0a0", "font.family": "Noto Sans", "font.size": 17, "axes.edgecolor": "#555555"})
f, ax = plt.subplots(2, 3, figsize=(13, 9.6), facecolor="#0c0c0c", gridspec_kw={"height_ratios": [1, 1]})
for i, (g, a) in enumerate((("GOLDEN", RG), ("HARVEST", RH), ("NODE", RN))):
    n, t, D, s, d1, d2 = best(g); D, s = float(D), float(s); q = seq(n); h, w = a.shape[:2]; k = np.round(int(t) + (np.arange(h) - (h - 1) / 2)[:, None] * D + (np.arange(w) - (w - 1) / 2)[None] * s).astype(int).clip(0, len(q) - 1)
    x = ax[0, i]; x.imshow(np.concatenate([a, np.full((h, max(2, w // 18), 3), 12.), q[k].astype(float)], 1).astype(np.uint8), interpolation="nearest", aspect="auto"); x.set_axis_off()
    x.set_title(f"{g}, beside {n.upper()}\ndifference {float(d1):.1f}, in the\nunused half {float(d2):.1f}", loc="left", fontsize=19)
    x = ax[1, i]; x.set_facecolor("#0c0c0c"); p = a.reshape(-1, 3); x.scatter(p.max(1), p.min(1), s=3, c=np.clip(p / 255 * 1.15 + .08, 0, 1), linewidths=0); x.set_xlim(0, 260); x.set_ylim(0, 260); x.set_xlabel("highest of the three"); x.set_xticks([0, 100, 200]); x.set_yticks([0, 100, 200]); x.set_title(f"{g}, colors", loc="left", fontsize=19)
    if g == "HARVEST": x.plot([40, 210], [.14 * 40 + 7.8, .14 * 210 + 7.8], color="#ffffff", lw=.8); x.annotate("0.14 × highest + 7.8", (120, 25), (30, 90), arrowprops={"arrowstyle": "-", "color": "#a0a0a0"}, fontsize=17)
    for e in ("top", "right"): x.spines[e].set_visible(False)
ax[1, 0].set_ylabel("lowest of the three"); f.tight_layout(); f.savefig("analysis/flags/fig-flags.png", dpi=110, facecolor="#0c0c0c")
