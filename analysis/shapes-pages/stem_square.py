"""Draws the calculated square beside STEM's large disc on a dark ground, and gives the size of every disc from the fit. Uses analysis/stem-blender/.
nice python3 -B analysis/shapes-pages/stem_square.py > analysis/shapes-pages/stem_square.txt"""
import sys; sys.path.insert(0, "analysis/stem-blender"); from data import *; from shapes import *; sub = subdivide(*PLANE, 5).mean(1)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
BG = "#0c0c0c"; M = rounds().mean(2)[:3]; reach = np.linalg.norm(sub - sub.mean(0), axis=1).max()
for n, a in (("first", 7), ("Small disc", 11225), ("Disc 2", 13401), ("Disc 4", 17023), ("Disc 5", 19199), ("between", 21375), ("Large disc", 23551)):
    X = local(M, a)[0]; t, i = turn(X, sub); m = t(sub); print(f"{n}: groups {a} to {a + 2175}; radius of the fitted disc {i['k'] * reach:.1f} levels; share of the spread explained {1 - ((X - m) ** 2).sum() / ((X - X.mean(0)) ** 2).sum():.3f}")
c = m.mean(0); v = np.linalg.svd(m - c, full_matrices=False)[2][:2].T; f, ax = plt.subplots(1, 2, figsize=(10, 5.5), facecolor=BG)
for a, P, t in ((ax[0], m, "Calculated"), (ax[1], X, "STEM, large disc")):
    p = (P - c) @ v; a.plot(*p.T, lw=.5, c="#4a4a48", zorder=1); a.scatter(*p.T, c=np.arange(len(p)) / 1200 + .12, cmap="plasma", vmin=0, vmax=1, s=11, lw=0, zorder=2); a.set_aspect("equal"); a.set_xlim(-17.3, 17.3); a.set_ylim(-17.3, 17.3); a.axis("off"); a.set_title(t, fontsize=19, color="#f3f3f1")
f.subplots_adjust(left=.005, right=.995, top=.91, bottom=.005, wspace=.01); f.savefig("analysis/shapes-pages/stem-square.png", dpi=100, facecolor=BG)
