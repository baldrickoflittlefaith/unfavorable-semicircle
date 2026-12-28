"""figure.py : the loop's two edges with four descriptions of it. Usage as control.py > figure.txt; writes edges.png"""
from control import *; from cut import tonecut
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c", "text.color": "#e8e8e8", "axes.labelcolor": "#c8c8c8", "xtick.color": "#a8a8a8", "ytick.color": "#a8a8a8", "axes.edgecolor": "#444444", "font.size": 13})
cp = Copy((1, "rar")); st = cp.stats(cp.z); t = cp.t * 1e3; y = cp.z + 128; m, a, e, v = tonecut(cp)
k = np.arange(K_)[:, None] / R; dt = 1 / (R * 60); u = np.arange(a, e, dt); P = cp.p((k - u[None]) * R) / 60; w = 2 * np.pi * u / .012; tone_ = cp.B @ (P @ (v[0] + v[1] * np.cos(w) + v[2] * np.sin(w))) + 128
def text(s): n = len(s); q = np.array([ord(x) for x in s], float) - 128; c = cost(cp, n, st, q)[:, 2]; W = fine(cp, n)[0][c.argmin()]; return cp.B @ (W @ q) + 128, np.sqrt(c.min() / len(t))
sel = ["AGP", ".V>^", "9U/bI"]; T = {s: text(s) for s in sel}; fig, ax = plt.subplots(2, 2, figsize=(15, 9), sharex="col", gridspec_kw=dict(height_ratios=(1.5, 1), hspace=.12, wspace=.1)); C = ["#e69f00", "#56b4e9", "#cc79a7"]; X = [(0, 66), (357, 420.5)]
for i, (lo, hi) in enumerate(X):
    s = (t >= lo) & (t <= hi); ax[0, i].plot(t[s], y[s], color="#f2f2f2", lw=4, alpha=.55, label="CLEAN 1, right channel"); ax[0, i].plot(t[s], tone_[s], color="#3ddc84", lw=1.6, label="a plain tone, cut at both ends"); ax[0, i].set_ylim(50, 100); ax[1, i].set_ylim(-5, 5); ax[1, i].plot(t[s], (y - tone_)[s], color="#3ddc84", lw=1.8, label="the plain tone (%.2f)" % m)
    for (n, (q, f)), c in zip(T.items(), C): ax[1, i].plot(t[s], (y - q)[s], color=c, lw=1.4, label="%s in turn (%.2f)" % (n, f))
    ax[1, i].set_xlabel("thousandths of a second after the loop's beginning"); [x.grid(color="#262626") for x in ax[:, i]]; ax[0, i].set_title(("The beginning", "The end")[i], loc="left", fontsize=15)
ax[0, 0].set_ylabel("height, as a character number"); ax[1, 0].set_ylabel("sound less description"); ax[0, 0].legend(loc="upper right", frameon=False); ax[1, 0].legend(loc="lower right", frameon=False, ncol=2, fontsize=11); plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "edges.png"), dpi=90, bbox_inches="tight"); print("misfits: tone %.3f," % m, ", ".join("%s %.3f" % (n, f) for n, (q, f) in T.items()))
