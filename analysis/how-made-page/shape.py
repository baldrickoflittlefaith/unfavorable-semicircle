"""Draws how CULLET sends one face of a 3D object as six frames (shape.png), from the saved colour of every frame.
Run from the project's top folder: nice python3 -B analysis/how-made-page/shape.py"""
import sys; sys.path.insert(0, "analysis/diagrams-words")
from style import *
from PIL import Image
V = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(int); n = len(V) // 6; Q = V[:6 * n].reshape(n, 6, 3)
close = (np.abs(Q[:, 2] - Q[:, 3]).max(1) <= 0) & (np.abs(Q[:, 0] - Q[:, 5]).max(1) <= 0); s = np.stack([np.linalg.norm(Q[:, a] - Q[:, b], axis=1) for a, b in ((0, 1), (1, 2), (3, 4), (4, 5))], 1)
flat = Q[:, [0, 1, 2, 4], :2].astype(float); e = np.roll(flat, -1, 1) - flat; c = e[:, :, 0] * np.roll(e, -1, 1)[:, :, 1] - e[:, :, 1] * np.roll(e, -1, 1)[:, :, 0]; convex = (np.abs(np.sign(c).sum(1)) == 4)
k = int(np.argmax(np.where(close & convex, np.abs(c).min(1) + s.min(1), -1))); q = Q[k]; print("face", k + 1, "of", n, "frames", 6 * k, "to", 6 * k + 5, "at", round(k * 6 / 30, 1), "s", q.tolist(), "sides", s[k].round(1))
f, a = canvas(8.3); T = lambda x, y, s, c=INK, z=26, **o: a.text(x, y, s, va="center", fontsize=z, color=c, **o)
T(20, 32, "Six frames in a row, one color each", ORANGE, 31, weight="bold")
name = (1, 2, 3, 3, 4, 1)
for i in range(6):
    x = 20 + i * 161; box(a, x, 62, 154, 76, q[i] / 255); T(x + 77, 100, f"corner {name[i]}", INK, 24, ha="center")
    for j, l in enumerate(("red", "green", "blue")): T(x + 77, 164 + 34 * j, f"{l} {q[i][j]}", DIM, 23, ha="center")
for x, t in ((20, "first triangle"), (503, "second triangle")): a.plot([x, x + 476], [262, 262], color=BLUE, lw=4); T(x + 238, 288, t, BLUE, 25, ha="center")
T(20, 352, "One face", ORANGE, 31, weight="bold"); T(470, 352, "86,880 faces: the object", ORANGE, 31, weight="bold")
p = q[[0, 1, 2, 4], :2].astype(float); m = (p.min(0) + p.max(0)) / 2; z = 250 / np.ptp(p, 0).max(); xy = np.c_[(p[:, 0] - m[0]) * z + 200, -(p[:, 1] - m[1]) * z + 560]
a.add_patch(plt.Polygon(xy, fc=FAINT, ec=INK, lw=4)); a.plot(*xy[[0, 2]].T, color=BLUE, lw=4, ls="--"); mid = xy.mean(0)
for i in range(4): d = xy[i] - mid; d = d / np.linalg.norm(d) * 34; a.plot(*xy[i], "o", ms=16, color=tuple(q[[0, 1, 2, 4][i]] / 255), mec=INK, mew=2); T(*(xy[i] + d), str(i + 1), ORANGE, 30, ha="center", weight="bold")
im = np.asarray(Image.open("analysis/cullet-shape/faces.png").convert("RGB").crop((20, 140, 760, 700))); a.imshow(im, extent=(470, 980, 390 + 510 * 560 / 740, 390), aspect="auto", interpolation="antialiased")
T(20, 796, "Red is the distance across, green the height, blue the depth", DIM, 25); a.set_xlim(0, 1000); a.set_ylim(830, 0)
f.savefig("analysis/how-made-page/shape.png", dpi=100, pil_kwargs={"optimize": True})
