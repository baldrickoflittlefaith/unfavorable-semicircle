"""The figure.   nice PYTHON -B analysis/point-source/figure.py WORK"""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as p; S = sys.argv[1]
Z = np.load(S + "/un.npz"); V, f = Z["V"] - 16, Z["f"]; Q = np.load(S + "/Q.npy"); BG, FG = "#0c0c0c", "#d8d8d8"; p.rcParams.update({"font.size": 11, "text.color": FG, "axes.labelcolor": FG, "xtick.color": "#999", "ytick.color": "#999"}); fig = p.figure(figsize=(16, 5.6), facecolor=BG)
M = Q.mean(1); st = np.linalg.norm(np.diff(M, axis=0), axis=1); y = [np.nanmean(st[k::16][:2660]) for k in range(16)]
a = fig.add_axes([.045, .13, .27, .74], facecolor=BG); a.bar(np.arange(1, 17), y, color=["#4da3ff"] * 15 + ["#ff9d3b"], width=.75); a.set_xlabel("face number within a group of 16"); a.set_ylabel("mean step to the next face (color levels)"); a.set_title("Every 16th step is a jump"); a.annotate("to the next\nlarger face", (16, y[-1]), (11.2, y[-1] * .86), color="#ff9d3b"); [a.spines[k].set_color("#444") for k in a.spines]; a.set_xticks([1, 4, 8, 12, 16])
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
def view(rect, V, f, title, az, sign=1):
    a = fig.add_axes(rect, projection="3d", facecolor=BG); q = V[f]; n = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9; lig = np.array([.4, -.5, .77]); sh = .3 + .7 * np.abs(n @ lig); h = np.linspace(0, 1, len(f)); c = p.cm.viridis(.15 + .8 * h)[:, :3] * sh[:, None]; a.add_collection3d(Poly3DCollection(q, facecolors=c, edgecolors="#0c0c0c", linewidths=.15)); [g(-13.5, 13.5) for g in (a.set_xlim, a.set_ylim, a.set_zlim)]; a.set_box_aspect((1, 1, 1), zoom=1.45); a.set_axis_off(); a.view_init(25, az); fig.text(rect[0] + rect[2] / 2, .905, title, ha="center", fontsize=13)
view([.33, .02, .33, .88], V, f, "The 2,672 larger faces, from outside", 60); view([.66, .02, .33, .88], V, f, "The same, from the open side", 240)
fig.savefig("analysis/point-source/point-remesh-5.png", dpi=100, facecolor=BG)
