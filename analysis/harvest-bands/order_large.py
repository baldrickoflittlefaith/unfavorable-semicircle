"""order.png again, 1,000 pixels wide with larger letters: the same points, order and random order as in figure.py.
  PYTHON -B analysis/harvest-bands/order_large.py          from the project's top folder"""
import sys; sys.path[:0] = ["analysis/harvest-bands"]
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap as LC
from squares import squares
S = squares(); r = S[:, 0].astype(int); X = S[:, 2:4]; O = np.array([-10.5, -11]); ink, dim = "#f3f3f1", "#a5a5a2"
M = np.array([np.median(X[r == i], 0) for i in range(70)]); rng = np.random.default_rng(3); cm = LC.from_list("b", ["#24507f", "#5aa9ff", "#e8f3ff"])
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 24}); f, ax = plt.subplots(2, 2, figsize=(10, 12.6), facecolor="#0c0c0c"); ax = ax.ravel()
for a, i, t in ((ax[0], np.arange(45), "Rows 630 to 674,\nin the order sent"), (ax[1], np.arange(46, 70), "Rows 676 to 699,\nin the order sent"), (ax[2], rng.permutation(45), "Rows 630 to 674,\nin a random order")):
    a.set_facecolor("#0c0c0c"); q = M[i]
    for k in range(9):
        w = 1.8 if k == 4 else 1 if k % 2 == 0 else .6
        a.plot([O[0] + 138 * k / 8] * 2, [O[1], O[1] + 138], color="#5a5a58", lw=w, zorder=0); a.plot([O[0], O[0] + 138], [O[1] + 138 * k / 8] * 2, color="#5a5a58", lw=w, zorder=0)
    a.plot(q[:, 0], q[:, 1], color="#a5a5a2", lw=1.4, zorder=1); c = a.scatter(q[:, 0], q[:, 1], c=np.arange(len(i)), cmap=cm, s=75, zorder=2, edgecolor="#0c0c0c", vmin=0, vmax=44)
    for k, w in ((0, "first"), (len(i) - 1, "last")): a.annotate(w, q[k], (0, 8), textcoords="offset points", ha="center", color="#ff8a3d", fontsize=24, zorder=3)
    a.set_title(t, loc="left", fontsize=25, color=ink); a.set_aspect("equal"); a.set_xlim(O[0], O[0] + 138); a.set_ylim(O[1], O[1] + 138); a.set_xticks([0, 60, 120]); a.set_yticks([0, 60, 120]); a.tick_params(colors=dim, length=0)
    a.set_xlabel("red", color=ink, labelpad=0); a.set_ylabel("green", color=ink, labelpad=-14); [s.set_visible(False) for s in a.spines.values()]
ax[3].axis("off"); b = f.colorbar(c, ax=ax[3], orientation="horizontal", fraction=.12, pad=-.7, ticks=[0, 22, 44]); b.set_label("place in the order", color=ink); b.ax.tick_params(colors=dim); b.outline.set_visible(False)
f.subplots_adjust(.1, .08, .97, .94, .24, .42); f.savefig("analysis/harvest-bands/order.png", dpi=100, facecolor="#0c0c0c")
