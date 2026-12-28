"""Figure for the BREADTH page.   nice PYTHON -B analysis/breadth-point/figure.py WORK"""
import numpy as np, sys; sys.path.insert(0, "analysis/breadth-point"); from spin import frames, L; import spin
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
BG = "#0c0c0c"; plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": "#e6e6e6", "font.size": 13}); W = sys.argv[1]; E = np.load(W + "/edges-1.npy"); P, g, c = frames(1); C = np.array([111.2, 107, 109.])
def face(k):                                               # corners of group k as sent
    m = np.flatnonzero(g == k); q = np.full((4, 3), np.nan)
    for i in range(4):
        if (c[m] == i).any(): q[i] = P[m[c[m] == i]].mean(0) - C
    return q
r = np.hypot(E[..., 0], E[..., 1])
# the first band with an edge over 30 levels long whose nearer end is 35 to 60 levels from the axis
for j in range(1, len(E)):
    if L(E[j, 0] - E[j, 1]) > 30 and 35 < r[j].min() < 60: break
ring = [face(9 + 16 * j + s) for s in range(16)]
for s in range(16):                                        # a left-out corner is taken from the neighbouring face that shares it
    n, b = ring[(s + 1) % 16], ring[s - 1]
    for i, o in ((3, n[0]), (2, n[1]), (0, b[3]), (1, b[2])):
        if np.isnan(ring[s][i, 0]): ring[s][i] = o
t = 2 * np.pi * np.arange(17) / 16; R = lambda e, a: np.stack([np.cos(a) * e[0] - np.sin(a) * e[1], np.sin(a) * e[0] + np.cos(a) * e[1], np.full_like(a, e[2])], -1)
fig = plt.figure(figsize=(12.6, 4.9)); ax = [fig.add_subplot(1, 3, i + 1, projection="3d") for i in range(3)]; O, B, G = "#d95926", "#3987e5", "#8a8a8a"
for a in ax: a.set_axis_off(); a.view_init(28, -60); a.set_proj_type("ortho")
e = E[j]; a = ax[0]; u, v = R(e[0], t), R(e[1], t)
for s in range(16): a.plot(*np.stack([u[s], v[s]]).T, color=G, lw=1); 
a.plot(*u.T, color=G, lw=1); a.plot(*v.T, color=G, lw=1); a.plot(*e.T, color=O, lw=4); a.plot([0, 0], [0, 0], [e[:, 2].min() - 45, e[:, 2].max() + 45], color="#e6e6e6", lw=1, ls=(0, (4, 4)))
a = ax[1]
for s, q in enumerate(ring): z = np.r_[q, q[:1]]; a.plot(*z.T, color=O if s == 0 else B, lw=2.4 if s == 0 else 1.5, zorder=9 if s == 0 else 2)
a.plot([0, 0], [0, 0], [e[:, 2].min() - 45, e[:, 2].max() + 45], color="#e6e6e6", lw=1, ls=(0, (4, 4)))
l = np.concatenate([u, v]); 
for a in ax[:2]: m = 78; a.set_xlim(-m, m); a.set_ylim(-m, m); a.set_zlim(l[:, 2].mean() - m, l[:, 2].mean() + m); a.set_box_aspect((1, 1, 1), zoom=1.45)
a = ax[2]; h = E[1:]; keep = L(h).max(1) < 22; x = h[keep][:2500]
from mpl_toolkits.mplot3d.art3d import Line3DCollection
a.add_collection3d(Line3DCollection(x, colors=O, linewidths=.5, alpha=.6)); m = 21; a.set_xlim(-m, m); a.set_ylim(-m, m); a.set_zlim(-m, m); a.set_box_aspect((1, 1, 1), zoom=1.45)
for a, s in zip(ax, ("One edge turned in 16 steps\n(calculated)", f"16 faces of BREADTH 1, as sent\n(group {9 + 16 * j:,} on; first face orange)", "2,500 edges before the turn\n(recovered; inner spheres only)")): a.set_title(s, fontsize=13, y=1.0)
fig.subplots_adjust(0, 0, 1, .9, 0); fig.savefig("analysis/breadth-point/breadth-turned-edges.png", dpi=110); print("band", j, "edge", e.round(1).tolist())
