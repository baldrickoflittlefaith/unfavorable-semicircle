"""The double places of DUAL and cuts through the largest.  PYTHON -B figure.py SCRATCH     Reads dual-map.npz, written by dual.py"""
import sys
from common import *
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = sys.argv[1]
sys.path.insert(0, os.path.join(HERE, "..", "dual-raw"))
from depths import first, U
z = np.load(W + "/dual-map.npz")
keep = z["keep"]                            # [red, green]
F = first()                                 # [255 - green, red], depth of the first surface
lab, n = nd.label(keep)
size = np.bincount(lab.ravel())[1:]
order = np.argsort(-size)[:3]
rows = len(order)
plt.rcParams.update({"font.size": 12, "text.color": "#e8e8e8", "axes.labelcolor": "#e8e8e8", "xtick.color": "#bdbdbd", "ytick.color": "#bdbdbd", "axes.edgecolor": "#666", "axes.facecolor": "#0c0c0c", "figure.facecolor": "#0c0c0c"})
fig = plt.figure(figsize=(14, 7.6))
g = fig.add_gridspec(rows, 2, width_ratios=(1.05, 1), hspace=.32, wspace=.13, left=.055, right=.985, top=.93, bottom=.075)
a = fig.add_subplot(g[:, 0])
a.imshow(np.where(np.isnan(F), np.nan, F), cmap="gray_r", vmin=0, vmax=165, extent=(-.5, 255.5, -.5, 255.5))
over = np.zeros((256, 256, 4))
over[keep.T[::-1]] = (1, .55, .1, .9)
a.imshow(over, extent=(-.5, 255.5, -.5, 255.5), interpolation="nearest")
a.set(xlim=(0, 248), ylim=(12, 252), xlabel="Red (across), levels", ylabel="Green (up), levels")
a.set_title("Near side; nearer is brighter. Orange: two or more pieces,\none behind the other, at all three cube sizes", fontsize=12)
for k, i in enumerate(order):
    m = lab == i + 1
    x, y = np.nonzero(m)
    row = np.bincount(y).argmax()           # the green level at which the area is widest
    r = x[y == row]
    c = "ABC"[k]
    a.plot([r.min() - 22, r.max() + 22], [row, row], color="#6ec6ff", lw=1.4)
    a.text(r.max() + 25, row, c, color="#6ec6ff", fontsize=15, va="center", weight="bold")
    b = fig.add_subplot(g[k, 1])
    q = U[np.abs(U[:, 1] - row) <= 1]
    b.axvspan(r.min() - .5, r.max() + .5, color=(1, .55, .1), alpha=.25, lw=0)
    b.plot(q[:, 0], q[:, 2], ".", color="#e8e8e8", ms=2.5)
    lo, hi = (r.min() + r.max()) / 2 - 62, (r.min() + r.max()) / 2 + 62
    b.set(xlim=(lo, hi), ylim=(126, -3), ylabel="Blue (depth), levels")
    b.set_title("Cut %s, at green %d, seen from above; near side at the top.\nShaded: the double place" % (c, row), fontsize=12)
    if k == len(order) - 1:
        b.set_xlabel("Red (across), levels")
fig.savefig(os.path.join(HERE, "double-places.png"), dpi=90)
