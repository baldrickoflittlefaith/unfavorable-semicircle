"""Draws the order in which DUAL's points are posted (box-order.png). Run from the project folder: nice python3 -B analysis/diagrams-sound/box_order.py
The points and the box around them are those of analysis/point-order/faces.py. "Box 1" is the box whose points come first, and so on."""
import sys; sys.path[:0] = ["analysis/diagrams-sound", "analysis/point-order"]
from look import *; from faces import load, frame, orient, CUBE, WAY
c, s = CUBE["dual"]; U = orient((load("dual") @ frame("dual").T - (np.array(c) - s / 2)) / s, *WAY["dual"]).clip(0, .99999); N = len(U)
box = lambda V: (V >= .5) @ np.array([4, 2, 1]) + 1; B = box(U); t = np.arange(N)
print("points", N, "| points in each box", np.bincount(B)[1:].tolist(), "| middle place of each box's points, share of the way", [round(float(np.median(t[B == k]) / N), 3) for k in range(1, 9)])
main = B == np.maximum.accumulate(np.where(t < .985 * N, B, 0)); m = np.array([np.bincount(B[a:a + 1000], minlength=9).argmax() for a in range(0, N, 1000)]); print("commonest box in each 1,000 points:", "".join(map(str, m)))
for k in range(1, 9): b = box((U[B == k] * 2) % 1); print("  inside box", k, "commonest small box, in twenty steps:", "".join(str(np.bincount(q, minlength=9).argmax()) for q in np.array_split(b, 20)), "| points", np.bincount(b, minlength=9)[1:].tolist())
corner = lambda k: np.array([(k - 1) >> 2 & 1, (k - 1) >> 1 & 1, (k - 1) & 1]); flat = lambda V: np.c_[V[:, 0] + .62 * V[:, 2], V[:, 1] + .36 * V[:, 2]]; ZOOM = 3
E = [(p, q) for p in range(8) for q in range(8) if p < q and bin(p ^ q).count("1") == 1]; C8 = np.array([[p >> 2 & 1, p >> 1 & 1, p & 1] for p in range(8)], float)
def cube(ax, V, b, gap, special=None, most=26000):
    g = np.random.default_rng(0).permutation(len(V))[:most]
    for k in (6, 8, 2, 4, 5, 7, 1, 3):          # the back ones first
        o = corner(k) * gap; col = ORANGE if k == special else BLUE; f = flat(C8 / 2 * .98 + corner(k) / 2 + o)
        for p, q in E: ax.plot(*f[[p, q]].T, color=col if k == special else DIM, lw=2.4 if k == special else 1.4, zorder=2)
        w = flat(V[g][b[g] == k] + o); ax.scatter(*w.T, s=1.1, color=ORANGE if k == special else INK, lw=0, zorder=1)
        n = f[2 if not k & 1 else 0]; ax.text(*(flat((corner(k) / 2 + o + np.array([.05, .05 if k % 4 in (1, 2) else .45, 0]))[None])[0]), str(k), fontsize=30, color=BG, ha="center", va="center", zorder=5, bbox=dict(boxstyle="circle,pad=.18", fc=ORANGE if k == special else BLUE, ec="none"))
    ax.set_aspect("equal"); bare(ax)
fig = plt.figure(figsize=(10, 14.6)); fig.text(.02, .978, "DUAL's points in their box, cut into eight and pulled apart", va="center", fontsize=24)
cube(fig.add_axes([.02, .47, .96, .49]), U, B, np.array([.34, .34, .62]), ZOOM)
def strip(b, h, title, b_, use, ticks, col):
    """box number of a sample of the points, in the order they were posted"""
    fig.text(.02, b + h + .018, title, va="center", fontsize=24); ax = fig.add_axes([.07, b, .91, h]); n = len(use); g = np.sort(np.random.default_rng(1).choice(n, 9000, False)); y = np.searchsorted(ticks, b_[use[g]]); ax.scatter(g, y + np.random.default_rng(2).uniform(-.3, .3, len(g)), s=3, lw=0, color=[col(v) for v in b_[use[g]]])
    ax.set_xlim(0, n); ax.set_ylim(-.6, len(ticks) - .4); ax.set_yticks(range(len(ticks))); ax.set_yticklabels(ticks); ax.tick_params(length=0, labelsize=21, colors=INK); ax.set_xticks([0, n]); ax.set_xticklabels(["first", "last"]); ax.get_xticklabels()[1].set_ha("right"); [v.set_visible(False) for v in ax.spines.values()]
strip(.225, .19, "Which box each point is in, from first posted to last", B, np.arange(N), np.arange(1, 9), lambda k: ORANGE if k == ZOOM else INK)
z = np.flatnonzero(B == ZOOM); b = np.zeros(N, int); b[z] = box((U[z] * 2) % 1); strip(.035, .115, f"The same inside box {ZOOM}, cut into eight again", b, z, np.unique(b[z]), lambda k: ORANGE)
fig.savefig(O + "box-order.png", dpi=100)
