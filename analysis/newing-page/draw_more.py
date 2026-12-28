"""Two more pictures for the Stabilitory Newing page. Run from the project folder: nice python3 -B analysis/newing-page/draw_more.py
1. full.png: BROTHER 55's real frames, and the row of the picture that they fill.  2. text-shuffled.png: RATE's bars as text, opened as a picture 572 wide, with the frames in order and in random order."""
import glob, subprocess, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
BG, INK, DIM, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#e76624"; O = "analysis/newing-page/"; P = "viewer/composites/columns/"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "savefig.facecolor": BG, "text.color": INK})
def show(fig, box, im, **k): x = fig.add_axes(box); x.imshow(im, interpolation="nearest", aspect="auto", **{"cmap": "gray", "vmin": 0, "vmax": 255, **k}); x.set_xticks([]); x.set_yticks([]); [v.set(color="#55555a", lw=1.5) for v in x.spines.values()]; return x
f = glob.glob("stabilitory-newing-BROTHER/*BROTHER 55-*")[0]
F = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 50, 50, 3); print("frames in BROTHER 55:", len(F))
b = np.fromfile(P + "brother.col", np.uint8).reshape(50, -1)[2].reshape(100, 100).astype(int)
S = [97, 98, 99]; H = [int((F[s * 30 + 15, :38, 2].mean(-1) >= 128).sum()) for s in S]; print("bar 3 in the frames", H, "in the picture's last row", b[99, S].tolist()); assert H == b[99, S].tolist()
fig = plt.figure(figsize=(10, 15.2)); A = 15.2
fig.text(.02, 1 - .35 / A, "The last three sets of bars in BROTHER 55", va="center")
for i, s in enumerate(S): show(fig, [.02 + i * .327, 1 - 4.25 / A, .306, 3.06 / A], F[s * 30 + 15]); fig.text(.02 + i * .327, 1 - .87 / A, f"1:{s - 60}", va="center", color=DIM)
fig.text(.02, 1 - 4.65 / A, "At 1:40 the pictures end. The sound goes on to 3:00", va="center", color=ORANGE)
im = b * np.where(np.arange(100) < 99, .55, 1)[:, None]; x = show(fig, [.02, .3 / A, .96, 9.5 / A], im, vmax=38); x.plot([-.5, 99.5], [98.35, 98.35], color=ORANGE, lw=5); x.set_xlim(-.5, 99.5); x.set_ylim(99.5, -.5)
fig.text(.02, 1 - 5.2 / A, "BROTHER 55 is the row under the orange line", va="center"); fig.savefig(O + "full.png", dpi=100); plt.close()
a = np.fromfile(P + "rate.col", np.uint8).reshape(50, -1); C = np.frombuffer(b"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ", np.uint8)
def text(a): t = np.concatenate([C[np.minimum(a.T, 35)], np.tile(np.array([13, 10], np.uint8), (a.shape[1], 1))], 1).ravel(); return t[:len(t) // 572 * 572].reshape(-1, 572)
u, v = text(a), text(a[:, np.random.default_rng(1).permutation(a.shape[1])]); fig = plt.figure(figsize=(10, 9.4))
for i, (im, t) in enumerate(((u, "Frames in the right order"), (v, "Frames in random order"))): show(fig, [.02, .515 - i * .5, .96, .425], im[400:520, :286], vmin=40, vmax=95); fig.text(.02, .968 - i * .5, t, va="center")
fig.savefig(O + "text-shuffled.png", dpi=100)
