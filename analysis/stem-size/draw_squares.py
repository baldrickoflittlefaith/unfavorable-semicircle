"""Draws STEM's first groups of frames as squares in space (stem-squares.png).  nice python3 -B analysis/stem-size/draw_squares.py"""
import sys, numpy as np; sys.path[:0] = ["analysis/diagrams-sound"]
from look import *
P = np.fromfile("viewer/composites/one-offs/stem.rgb", np.uint8).reshape(-1, 3).astype(float)[:36].reshape(6, 6, 3)
fl = lambda V: np.c_[V[:, 0] - .45 * V[:, 2], V[:, 1] - .33 * V[:, 2]]
f = plt.figure(figsize=(10, 14)); f.text(.03, .977, "Frames 19 to 24 of STEM", fontsize=26, va="center")
for i in range(6):
    x = f.add_axes([.03 + i * .157, .885, .15, .07]); x.imshow([[P[3, i] / 255]], aspect="auto"); bare(x); x.text(0, 0, "1  2  3  3  4  1".split()[i], fontsize=30, ha="center", va="center", color=INK if P[3, i].sum() < 330 else BG)
f.text(.03, .86, "Four colors, one repeated, then back to the first", fontsize=21, color=DIM, va="center")
ax = f.add_axes([.03, .37, .94, .475]); C = np.array([[x, y, z] for x in (0, 255) for y in (0, 255) for z in (0, 255)], float); F = fl(C)
def box(ax): [ax.plot(*F[[p, q]].T, color="#55555c", lw=1.4, zorder=1) for p in range(8) for q in range(8) if p < q and bin(p ^ q).count("1") == 1]; ax.set_aspect("equal"); bare(ax)
def sq(ax, g, big):
    q = fl(g[[0, 1, 2, 4, 5]]); ax.plot(*q.T, color=INK, lw=3 if big else 1.6, zorder=2); ax.scatter(*q[:4].T, s=1500 if big else 170, c=g[[0, 1, 2, 4]] / 255, edgecolors=INK, linewidths=1.5, zorder=3)
    if big: [ax.text(*q[k], str(k + 1), fontsize=26, ha="center", va="center", zorder=4, color=INK if g[[0, 1, 2, 4]][k].sum() < 330 else BG) for k in range(4)]
box(ax); sq(ax, P[3], True); f.text(.03, .34, "The corners of a square. The other first groups:", fontsize=24, va="center")
for i, w in enumerate((0, 1, 2, 4, 5), 1): a = f.add_axes([.02 + (i - 1) * .195, .1, .185, .22]); box(a); sq(a, P[w], False)
f.text(.03, .06, "Then the squares become tiny, and their middles draw the shape", fontsize=21, color=DIM, va="center"); f.savefig("analysis/stem-size/stem-squares.png", dpi=100)
