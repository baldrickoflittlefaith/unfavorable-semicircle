"""The drawings on the pages about the second channel's single videos. Run from the project folder, with matplotlib:
nice python3 -B analysis/second-pages/draw.py      Writes recover.png, lone.png, lanyard.png, holdout.png and bring-sizes.png beside this file."""
import subprocess
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.signal import stft
exec(open("analysis/second-pages/sounds.py").read().split('print("1.')[0])
OUT = "analysis/second-pages/"; BG = "#0c0c0c"; FG = "#e6e6e6"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "axes.labelcolor": FG, "xtick.color": FG, "ytick.color": FG, "axes.edgecolor": "#555", "font.size": 12})
def frames(f, s): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, s, s, 3)
def sheet(x, pick, fps, cols, name, gain=1, extra=0):
    rows = -(-len(pick) // cols); fig = plt.figure(figsize=(9, 9 / cols * 1.17 * rows + extra))
    h = 1 - extra / fig.get_figheight(); axs = []
    for i, k in enumerate(pick):
        a = fig.add_axes([(i % cols + .03) / cols, 1 - h * (i // cols + 1) / rows + .005, .94 / cols, h / rows * .82]); a.axis("off"); axs.append(a)
        a.imshow((x[k].astype(float) * gain).clip(0, 255).astype(np.uint8), interpolation="nearest"); a.set_title(f"{k / fps:.2f} s", fontsize=11, pad=3)
    return fig
x = frames(one("RECOVER"), 52); fig = sheet(x, [5, 22, 32, 45, 58, 70, 90, 97, 115, 130, 142, 152, 160, 200], 30, 7, "recover", extra=3.0)
y = snd(one("RECOVER"), c=2); t = np.arange(len(y)) / 44100
for j, (c, lab) in enumerate(((0, "left"), (1, "right"))):
    a = fig.add_axes([.1, .275 - .195 * j, .88, .16]); a.plot(t, y[:, c], lw=.4, color=("#6ab0ff", "#ffb45a")[c]); a.set_xlim(0, 6.95); a.set_ylabel(lab); a.axvline(154 / 30, color="#fff", lw=.8, ls=":")
    if j: a.set_xlabel("seconds. Dotted: the first blue frame", fontsize=11)
    else: [a.axvline(1.7294 * k, color="#777", lw=.8) for k in range(1, 5)]; a.set_xticklabels([])
fig.savefig(OUT + "recover.png", dpi=130); plt.close(fig)
x = frames(one("LONE"), 16); fig = sheet(x, list(range(306, 306 + 14 * 51, 51)), 30, 7, "lone", gain=4); fig.savefig(OUT + "lone.png", dpi=130); plt.close(fig)
x = frames(one("LANYARD"), 50); fig = sheet(x, [5, 14, 16, 20, 30, 45, 70, 100, 150, 200, 260, 320, 400, 449], 15, 7, "lanyard"); fig.savefig(OUT + "lanyard.png", dpi=130); plt.close(fig)
y = snd(one("HOLDOUT"), 16000, 1500, 20)[:, 0]; f, tt, Z = stft(y, 16000, nperseg=1024, noverlap=768); D = 20 * np.log10(np.abs(Z) + 1e-6); D -= D.max()
fig, a = plt.subplots(figsize=(9, 4.2)); a.pcolormesh(tt, f, D, vmin=-60, vmax=0, cmap="gray", shading="nearest", rasterized=True); a.set_ylim(0, 3500); a.set_xlabel("seconds after 25:00"); a.set_ylabel("pitch, Hz"); a.set_xticks(range(0, 21, 2))
for k in range(20): a.plot([k + .206] * 2, [3380, 3500], color="#ffb45a", lw=2)
fig.tight_layout(); fig.savefig(OUT + "holdout.png", dpi=130); plt.close(fig)
from PIL import Image
b = np.asarray(Image.open(OUT + "bring.png")); s = 4; L = b[:73 * s, :147 * s]; R = b[:, 147 * s + 24:]
fig = plt.figure(figsize=(9, 5)); a = fig.add_axes([.01, .02, .47, .88]); a.imshow(L, interpolation="nearest"); a.set_anchor("N"); a.axis("off"); a.set_title("As saved: 147 frames to a row, 73 rows", fontsize=12)
a = fig.add_axes([.52, .02, .47, .88]); a.imshow(R, interpolation="nearest"); a.set_anchor("N"); a.axis("off"); a.set_title("147 × 147, missing pixels filled in", fontsize=12)
fig.savefig(OUT + "bring-sizes.png", dpi=130)
