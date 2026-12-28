"""Draws how HARVEST's top left holds two pictures (two-in-one.png). Run from the project folder: nice python3 -B analysis/diagrams-sound/two_in_one.py
Repeated columns are left out as in analysis/dithering/load.py, and the second picture is on the pixels found there: every second one of every second row, starting at row 3, column 1 (counted from 0)."""
import sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *
h = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8)[:750 * 700 * 3].reshape(700, 750, 3)[:, np.arange(750) % 15 != 8]; Y, X = (int(v) for v in sys.argv[1:3]) if sys.argv[2:] else (228, 28); assert Y % 2 == 0 and X % 2 == 0
w = h[2:320, :372].astype(float).mean(-1); G = {(a, b): w[a::2, b::2] for a in (0, 1) for b in (0, 1)}; r = lambda p, q: np.corrcoef(G[p].ravel(), G[q].ravel())[0, 1]
print("likeness of the four sets of every second pixel of every second row, 1 is identical: the three others with each other", [round(r(p, q), 2) for p, q in (((0, 0), (0, 1)), ((0, 0), (1, 0)), ((0, 1), (1, 0)))], "| the second picture with each of them", [round(r((1, 1), q), 2) for q in ((0, 0), (0, 1), (1, 0))])
N, M = 32, 20; c = h[Y:Y + M, X:X + N]; second = np.zeros((M, N), bool); second[1::2, 1::2] = True
fig = plt.figure(figsize=(10, 11.4)); H = .96 * 10 / 11.4 * M / N; ax = bare(fig.add_axes([.02, .405, .96, H])); ax.imshow(c, interpolation="nearest", aspect="auto"); fig.text(.02, .97, f"HARVEST close up: {N} by {M} pixels", va="center"); 
for i, j in zip(*np.nonzero(second)): ax.add_patch(plt.Rectangle((j - .46, i - .46), .92, .92, fill=False, ec=ORANGE, lw=3))
h2 = .47 * 10 / 11.4 * M / N
A, B, H2, W2 = 130, 0, 150, 240
for k, (o, t, col) in enumerate(((1, "Only the orange ones", ORANGE), (0, "The pixels beside them", INK))):
    ax = bare(fig.add_axes([.02 + k * .49, .055, .47, h2])); ax.imshow(h[A + o:A + H2:2, B + o:B + W2:2], interpolation="nearest", aspect="auto"); fig.text(.02 + k * .49, .055 + h2 + .022, t, va="center", color=col); ax.add_patch(plt.Rectangle(((X - B) / 2, (Y - A) / 2), N / 2, M / 2, fill=False, ec=BLUE, lw=4))
fig.text(.02, .025, "A larger part. The blue box is the close up", va="center", color=DIM); fig.savefig(O + "two-in-one.png", dpi=100)
