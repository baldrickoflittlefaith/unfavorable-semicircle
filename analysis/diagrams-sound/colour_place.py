"""Draws how a colour becomes a place in a 3D composite (colour-place.png). Run from the project folder: nice python3 -B analysis/diagrams-sound/colour_place.py
The three colours are the ones in the page's table, looked up in BREADTH 0's own frames; the cloud is one colour for every tenth frame of the video."""
import sys, glob; sys.path[:0] = ["analysis/diagrams-sound"]
from look import *
f = sorted(glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*BREADTH 0-*"))[0]
P = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "2", "-i", f, "-vf", "select='not(mod(n,10))',scale=1:1:flags=area,format=rgb24", "-fps_mode", "passthrough", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 3).astype(float); print("frames read", len(P))
T = [(103, 106, 112), (131, 72, 74), (98, 119, 108)]
for t in T: d = np.abs(P - t).max(1); print(t, "nearest colour in the video", P[d.argmin()].tolist())
flat = lambda V: np.c_[V[:, 0] - .45 * V[:, 2] / 1, V[:, 1] - .33 * V[:, 2]]   # blue comes towards the reader: left and down
C = np.array([[x, y, z] for x in (0, 255) for y in (0, 255) for z in (0, 255)], float); E = [(p, q) for p in range(8) for q in range(8) if p < q and bin(p ^ q).count("1") == 1]
def box(ax, col=DIM):
    F = flat(C); [ax.plot(*F[[p, q]].T, color=col, lw=1.5, zorder=1) for p, q in E]; ax.set_aspect("equal"); bare(ax); ax.set_xlim(-150, 262); ax.set_ylim(-118, 262)
fig = plt.figure(figsize=(10, 18)); H = 18; fig.text(.02, 1 - .4 / H, "Three frames of BREADTH", va="center", fontsize=27)
for i, t in enumerate(T):
    x = fig.add_axes([.02 + i * .33, 1 - 2.0 / H, .12, 1.2 / H]); x.imshow([[np.array(t) / 255]], aspect="auto"); bare(x)
    fig.text(.155 + i * .33, 1 - 1.4 / H, f"red {t[0]}\ngreen {t[1]}\nblue {t[2]}", va="center", fontsize=23, linespacing=1.25)
fig.text(.02, 1 - 2.55 / H, "Follow the first: 103 across, 106 up, 112 toward you", va="center", fontsize=25, color=ORANGE)
a = fig.add_axes([.02, 1 - 10.2 / H, .96, 7.4 / H]); box(a); r, g, b = T[0]; w = flat(np.array([(0, 0, 0), (r, 0, 0), (r, g, 0), (r, g, b)], float))
a.plot(*w.T, color=ORANGE, lw=4, zorder=3); [a.scatter(*p, s=60, color=ORANGE, zorder=4) for p in w[:3]]
for t in T: q = flat(np.array([t], float))[0]; a.scatter(*q, s=520, color=np.array(t) / 255, edgecolor=INK, lw=2.5, zorder=5)
for p, s, ha in ((flat(np.array([[262., 0, 0]]))[0], "red", "left"), (flat(np.array([[0, 268., 0]]))[0], "green", "center"), (flat(np.array([[0, 0, 268.]]))[0], "blue", "right")): a.text(*p, s, ha=ha, va="center", fontsize=25, color=DIM)
a.set_xlim(-160, 300); a.set_ylim(-110, 280)
fig.text(.02, 1 - 10.6 / H, "All the colors of BREADTH 0, placed the same way", va="center", fontsize=25)
z = fig.add_axes([.02, .15 / H, .96, 6.9 / H]); box(z); q = flat(P); z.scatter(*q.T, s=2.2, lw=0, color=P / 255 * .75 + .25, zorder=2); z.set_xlim(-160, 300); z.set_ylim(-95, 262); fig.savefig(O + "colour-place.png", dpi=100)
