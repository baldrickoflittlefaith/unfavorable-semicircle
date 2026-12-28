"""PYTHON -B analysis/stem-blender/figure.py WORK   -> stem-blender.png"""
import sys; sys.path.insert(0, "analysis/stem-blender"); from pooled import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap as LC
W = sys.argv[1]; cm = LC.from_list("b", ["#b7d3f6", "#2a78d6", "#0d366b"]); INK, MUT = "#0b0b0b", "#52514e"; M = rounds().mean(2)[:3]; f, ax = plt.subplots(2, 2, figsize=(11, 11.6), facecolor="white")
def flat2(X, B): t, _ = turn(X, B); m = t(B); c = m.mean(0); v = np.linalg.svd(m - c, full_matrices=False)[2]; return (m - c) @ v[:2].T, (X - c) @ v[:2].T
def draw(a, p, t): a.plot(*p.T, lw=.45, c="#c3c2b7", zorder=1); a.scatter(*p.T, c=np.arange(len(p)), cmap=cm, s=13, lw=0, zorder=2); a.set_aspect("equal"); a.set_xlim(-18, 18); a.set_ylim(-18, 18); a.axis("off"); a.set_title(t, fontsize=12.5, color=INK)
X = local(M, 23551)[0]; m, x = flat2(X, sub); draw(ax[0, 0], m, "Calculated: a square subdivided five times"); draw(ax[0, 1], x, "STEM, disc F: groups 23,551 to 24,574")
X = local(M, 15577, 1446)[0]; m, x = flat2(X, np.load(W + "/remeshed.npy")); draw(ax[1, 0], m, "Blender 4.2.23: the thickened disc after Remesh, 1,446 faces"); draw(ax[1, 1], x, "STEM, disc C: groups 15,577 to 17,022")
for a in ax[:, 0]: a.plot([-15, -5], [-17.4] * 2, lw=2, c=MUT); a.text(-10, -16.9, "10 levels", ha="center", color=MUT, fontsize=10)
b = f.add_axes([.35, .035, .3, .012]); f.colorbar(plt.cm.ScalarMappable(cmap=cm), cax=b, orientation="horizontal", ticks=[0, 1]).ax.set_xticklabels(["first in the list", "last"], color=MUT, fontsize=10); b.tick_params(length=0); f.subplots_adjust(left=.01, right=.99, top=.965, bottom=.06, wspace=.01, hspace=.06); f.savefig("analysis/stem-blender/stem-blender.png", dpi=100)
