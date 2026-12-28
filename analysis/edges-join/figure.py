"""seams.png: four pictures moved by half, so that their edges meet in the middle, with the measurement below.   nice PY -B analysis/edges-join/figure.py FOLDER"""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path
Z = np.load(sys.argv[1] + "/pictures.npz"); plt.rcParams.update({"text.color": "#ddd", "axes.edgecolor": "#666", "xtick.color": "#ccc", "ytick.color": "#ccc", "axes.labelcolor": "#ddd", "font.size": 11})
f, X = plt.subplots(2, 4, figsize=(15, 6.6), facecolor="#0c0c0c", height_ratios=[3, 1.25], layout="constrained")
for k, (n, side, t) in enumerate((("BROTHER", "tb", "BROTHER, top and bottom"), ("SN BROTHER", "tb", "⊕BROTHER, top and bottom"), ("REDLOC", "lr", "REDLOC, left and right"), ("CFO", "lr", "CFO, left and right"))):
    a = Z[n]; g = a.mean(2).astype(float); h, w = g.shape; a = np.clip(a / np.percentile(a, 99), 0, 1) ** .7
    if n == "SN BROTHER": c = np.fromfile("viewer/composites/columns/brother.col", np.uint8).reshape(50, -1)[2]; g = c.reshape(100, 100).astype(float); a = np.repeat((g / g.max())[..., None], 3, 2)
    ax = X[0, k]; ax.imshow(np.roll(a, h // 2 if side == "tb" else w // 2, 0 if side == "tb" else 1), interpolation="nearest" if w < 200 else "antialiased"); ax.set_title(t, fontsize=12, pad=16); ax.set_xticks([]); ax.set_yticks([])
    kw = dict(color="#ff9a3c", lw=2.5)
    if side == "tb": ax.plot([-.035 * w, -.005 * w], [h // 2 - .5] * 2, clip_on=False, **kw); ax.plot([1.005 * w, 1.035 * w], [h // 2 - .5] * 2, clip_on=False, **kw)
    else: ax.plot([w // 2 - .5] * 2, [-.035 * h, -.005 * h], clip_on=False, **kw); ax.plot([w // 2 - .5] * 2, [1.005 * h, 1.035 * h], clip_on=False, **kw)
    ax.set_xlim(-.5, w - .5); ax.set_ylim(h - .5, -.5)
    G = g if side == "tb" else g.T; C = np.corrcoef(G); q = len(C); i, j = np.triu_indices(q, 1); m = (j - i >= q / 4) & (j - i <= q - q / 4); far = C[i[m], j[m]]; near = np.diagonal(C, 1); s = C[-1, 0]; ax = X[1, k]; ax.set_facecolor("#0c0c0c")
    for y, v, c in ((1, near, "#7fb2e5"), (0, far, "#8a8a8a")): v = v[np.isfinite(v)]; ax.plot(np.quantile(v, [.025, .975]), [y, y], color=c, lw=9, alpha=.55, solid_capstyle="butt"); ax.plot([np.median(v)] * 2, [y - .25, y + .25], color=c, lw=3)
    ax.axvline(s, color="#ff9a3c", lw=2.5); ax.text(s + .02, 1.62, "edges %.2f" % s, color="#ff9a3c"); ax.set_yticks([0, 1], ["distant lines", "neighbors"] if k == 0 else ["", ""]); ax.set_ylim(-.6, 2.1); ax.set_xlim(-.4, 1); ax.set_xlabel("likeness")
    for p in ("top", "right"): ax.spines[p].set_visible(False)
f.savefig(Path(__file__).resolve().parent / "seams.png", dpi=100, facecolor="#0c0c0c")
