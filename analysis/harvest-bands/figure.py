"""order.png, sheets.png and harvest-bands.model.json. PYTHON -B analysis/harvest-bands/figure.py WORK"""
import sys; sys.path[:0] = ["analysis/harvest-bands", "tools"]
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap as LC
from squares import squares; from model import save, points, lines
S = squares(); r = S[:, 0].astype(int); X = S[:, 2:4]; z = S[:, 4]; cm = LC.from_list("b", ["#b7d3f6", "#6da7ec", "#2a78d6", "#184f95", "#0d366b"]); O = np.array([-10.5, -11]); ink, mut = "#0b0b0b", "#52514e"
M = np.array([np.median(X[r == i], 0) for i in range(70)]); rng = np.random.default_rng(3)
def frame(a, t):
    for k in range(9): w = 1.4 if k == 4 else .7 if k % 2 == 0 else .4; a.plot([O[0] + 138 * k / 8] * 2, [O[1], O[1] + 138], color="#c3c2b7", lw=w, zorder=0); a.plot([O[0], O[0] + 138], [O[1] + 138 * k / 8] * 2, color="#c3c2b7", lw=w, zorder=0)
    a.set_title(t, loc="left", fontsize=11, color=ink); a.set_aspect("equal"); a.set_xlim(O[0], O[0] + 138); a.set_ylim(O[1], O[1] + 138); a.set_xlabel("red", color=mut); a.tick_params(colors="#898781")
    for s in a.spines.values(): s.set_visible(False)
f, ax = plt.subplots(1, 3, figsize=(16, 5.9), facecolor="#fcfcfb")
for a, i, t in ((ax[0], np.arange(45), "Rows 630 to 674, in the order sent"), (ax[1], np.arange(46, 70), "Rows 676 to 699, in the order sent"), (ax[2], rng.permutation(45), "For comparison: the rows of the first\npicture in a random order")):
    frame(a, t); a.set_facecolor("#fcfcfb"); q = M[i]
    for k in range(len(i) - 1): a.plot(q[k:k + 2, 0], q[k:k + 2, 1], color="#898781", lw=1.1, zorder=1)
    c = a.scatter(q[:, 0], q[:, 1], c=np.arange(len(i)), cmap=cm, s=70, zorder=2, edgecolor="#fcfcfb", linewidth=1.5, vmin=0, vmax=44)
    for k, (dy, w) in ((0, (6, "first")), (len(i) - 1, (6, "last"))): a.annotate(w, q[k], (0, 7), textcoords="offset points", ha="center", fontsize=10, color=ink)
ax[0].set_ylabel("green", color=mut); b = f.colorbar(c, ax=ax, shrink=.75, pad=.015); b.set_label("place in the order, by row", color=mut); b.outline.set_visible(False); f.savefig("analysis/harvest-bands/order.png", dpi=100, bbox_inches="tight", facecolor="#fcfcfb")
f, ax = plt.subplots(1, 2, figsize=(11, 5.6), facecolor="#fcfcfb")
for a, k, t in ((ax[0], r < 45, "Lower sheet, rows 630 to 674"), (ax[1], r > 45, "Upper sheet, rows 676 to 699, cut off")):
    frame(a, t); a.set_facecolor("#fcfcfb"); c = a.scatter(X[k, 0], X[k, 1], c=z[k], s=5, cmap=cm, vmin=7, vmax=13)
ax[0].set_ylabel("green", color=mut); b = f.colorbar(c, ax=ax, shrink=.8, pad=.02); b.set_label("blue (one step of the video is 2)", color=mut); b.outline.set_visible(False); f.savefig("analysis/harvest-bands/sheets.png", dpi=100, bbox_inches="tight", facecolor="#fcfcfb")
P = np.c_[X, z] * 2.0; Z = 60.; up = lambda q: np.c_[q[:, 0], q[:, 1], (q[:, 2] - 20) * 4 + Z + 40]; c = lambda k: (np.array(cm((r[k] - r[k].min()) / max(1, np.ptp(r[k])))) [:, :3] * 200 + 55)
Q = up(P).clip(0, 255); mm = up(np.c_[M, [z[r == i].mean() for i in range(70)]] * 2.0).clip(0, 255); seg = lambda i: np.stack([mm[i][:-1], mm[i][1:]], 1).reshape(-1, 3)
save("analysis/harvest-bands/harvest-bands.model.json", "HARVEST: the dark bands as positions, blue stretched four times", [points("Lower sheet, rows 630 to 674", Q[r < 45], tints=c(r < 45), size=1.6), points("Upper sheet, rows 676 to 699", Q[r > 45], "#ff9a4d", size=1.6), lines("Order of the rows, lower sheet", seg(np.arange(45)), "#8d8d92"), lines("Order of the rows, upper sheet", seg(np.arange(46, 70)), "#c98a5a", hidden=True)], box=False, about="Each dot is a square of six pixels. Red and green are enlarged twice, blue eight times.")
