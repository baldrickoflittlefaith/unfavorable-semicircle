"""Draws how the second part of FEND is read as a picture (fend-key.png). Run from the project folder: nice python3 -B analysis/diagrams-sound/fend_key.py
fend.npy holds every pixel of the series (analysis/ramps/fend.py). Each is the average of three frames, which are three corners of one square. The first 29,404 are the charts. In the rest, red is the place across, green the place down, blue the brightness."""
import sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *; import matplotlib.patheffects as pe
P = np.load("analysis/ramps/work/fend.npy")[29404:]; n = 200 * 297; first = P[:n]; C = first.round().astype(np.uint8).reshape(200, 297, 3); lit = P.max(1) > 6
def chart(Q):
    """average blue at each red, green; places without a point stay empty"""
    x, y = Q[:, 0].round().astype(int), Q[:, 1].round().astype(int); k = np.zeros((256, 256)); s = np.zeros((256, 256)); np.add.at(k, (y, x), 1); np.add.at(s, (y, x), Q[:, 2]); return np.where(k > 0, s / np.maximum(k, 1), np.nan)
A = chart(P[lit]); print("points", lit.sum(), "| blue levels, darkest to lightest", P[lit][:, 2].min().round(), P[lit][:, 2].max().round(), "| red reaches", P[:, 0].max().round())
want = ((145, 60), (60, 60), (106, 220)); rows = []
for x, y in want: d = np.abs(P[:, :2] - (x, y)).sum(1); rows.append(int(np.flatnonzero(d <= d.min() + .01)[0]))
print("examples", [(i, P[i].round().astype(int).tolist()) for i in rows])
fig = plt.figure(figsize=(10, 14)); fig.text(.02, .978, "The rest of FEND as posted, a small part", va="center"); ax = bare(fig.add_axes([.02, .8, .96, .16])); ax.imshow(C[:70], interpolation="nearest", aspect="auto")
fig.text(.02, .777, "Three of its squares, each averaged", va="center")
for k, i in enumerate(rows):
    c = P[i].round().astype(int); y = .745 - k * .035; ax = bare(fig.add_axes([.02, y - .013, .1, .026])); ax.imshow([[c / 255]], aspect="auto"); fig.text(.145, y, f"{k + 1}:  red {c[0]}, green {c[1]}, blue {c[2]}", va="center")
fig.text(.02, .631, "Put in place: red across, green down, blue is brightness", va="center")
ax = fig.add_axes([.12, .012, .8, .8 * 10 / 14]); ax.set_facecolor(BG); cm = plt.get_cmap("gray").copy(); cm.set_bad(BG); ax.imshow(A, cmap=cm, vmin=0, vmax=190, interpolation="nearest"); ax.set_xticks([0, 100, 200]); ax.set_yticks([0, 100, 200]); ax.xaxis.tick_top(); ax.tick_params(labelsize=21, colors=DIM)
for k, i in enumerate(rows): ax.scatter(P[i, 0], P[i, 1], s=230, fc="none", ec=ORANGE, lw=5, zorder=4); ax.text(P[i, 0] + 9, P[i, 1] - 7, str(k + 1), color=ORANGE, fontsize=32, weight="bold", zorder=5, path_effects=[pe.withStroke(linewidth=6, foreground=BG)])
ax.text(215, 128, "never\nposted", ha="center", va="center", color=DIM); fig.savefig(O + "fend-key.png", dpi=100)
