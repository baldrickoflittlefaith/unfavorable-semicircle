"""Three more pictures for the BRILL page: width.png, pauses.png and two-frames.png. Run from the project folder:
nice python3 -B analysis/brill-page/draw2.py"""
import sys, glob, subprocess, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, "analysis/brill-page"); from width import L
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#5aa9ff", "#ff8a3d"; O = "analysis/brill-page/"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 24, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": DIM, "axes.spines.top": False, "axes.spines.right": False})

fig, a = plt.subplots(figsize=(10, 5.6), layout="constrained"); k = np.arange(1, 5001); a.plot(k, [L[i] for i in k], color=BLUE, lw=2.5)
for i in (1000, 2000, 3000, 4000): a.text(i, L[i] + .03, f"{L[i]:.2f}", ha="center", color=ORANGE, fontsize=26)
a.set_xticks([0, 1000, 2000, 3000, 4000, 5000]); a.set_xticklabels(["0", "1,000", "2,000", "3,000", "4,000", ""]); a.set_ylim(-.15, 1); a.set_yticks([0, .5, 1]); a.set_xlim(0, 5000)
a.set_xlabel("Distance between the two numbers"); a.set_ylabel("Likeness of brightness"); fig.savefig(O + "width.png", dpi=100); plt.close()

pause = {}                                                                 # mean pause before each character, as printed by analysis/mnat-repo/first/seven_letters.py
for i, l in enumerate(T := open("analysis/mnat-repo/first/seven_letters.txt", encoding="utf-8").read().splitlines()):
    if l.startswith("BRILL "): pause = {q[0]: float(q[2:]) for q in T[i + 1].split("|")[0].split("before", 1)[1].split()}
long = {q[0]: float(q[1]) for q in (l.split("\t") for l in open("analysis/mnat-repo/first/voice_lengths.tsv", encoding="utf-8"))}; assert len(pause) == 36 == len(long)
x = np.array([long[c] for c in pause]); y = np.array(list(pause.values())); f = np.polyfit(x, y, 1); print("likeness", np.corrcoef(x, y)[0, 1], "slope", f[0])
fig, a = plt.subplots(figsize=(10, 7), layout="constrained"); a.plot([1.45, 2.24], np.polyval(f, [1.45, 2.24]), color=DIM, lw=2, ls="--")
a.plot(x, y, "o", color=BLUE, ms=11)
for c, dx, dy in (("8", .02, 0), ("F", .02, 0), ("V", -.02, 0), ("A", 0, .35), ("X", .02, 0), ("4", -.02, 0), ("J", .02, -.05), ("B", .02, -.1), ("7", 0, .35), ("S", .02, 0), ("G", 0, .35), ("Y", 0, .35)): a.text(long[c] + dx, pause[c] + dy, c, ha="center", va="center", fontsize=28)
a.set_xlim(1.42, 2.26); a.set_ylim(16, 23.4); a.set_xlabel("Length of the recording, seconds"); a.set_ylabel("Mean pause, seconds"); fig.savefig(O + "pauses.png", dpi=100); plt.close()

z = np.load("analysis/brill-dots/dots.npz"); N = next(int(n) for n, c, b in zip(z["num"], z["count"], z["back"]) if n >= 28546 and c == 10 and 40 < b < 62)
def frame(f): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "1", "-i", f, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE).stdout, np.uint8).reshape(50, 50, 3)
fig = plt.figure(figsize=(10, 5.35))
for u, f, t in ((.01, glob.glob("one-offs/first-channel/♐BRILL B-*.mp4")[0], "BRILL B"), (.51, glob.glob(f"archive-org/first-channel-clips/brill/♐BRILL {N}-*.mp4")[0], f"BRILL {N}")):
    a = fig.add_axes([u, .01, .48, .48 * 10 / 5.35]); a.imshow(frame(f), interpolation="nearest"); a.axis("off"); fig.text(u, .93, t, fontsize=27)
fig.savefig(O + "two-frames.png", dpi=100); print("BRILL", N)
