"""How LOCK's left channel makes a picture, drawn in three steps. Nothing is cleaned; one fixed grey scale is used for the whole picture.
The icon is in the sound as a mirrored negative, so step 2 is mirrored back and drawn with loud as dark.
Run from the project's top folder, with LOCK's sound as raw floats, and any Python that has numpy and matplotlib:
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le LOCK.f32
  python3 -B analysis/lock-page/sound_picture.py LOCK.f32"""
import numpy as np, sys, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
RATE, STEP, WIDE, ROWS = 48000, 128, 256, 264          # samples a second, samples to a pixel, pixels to a row, rows drawn
TOP, SHIFT, FROM = 1.0, 55, 64                          # height drawn as black; sideways move, so that it doesn't wrap; first sample, so that each step holds one peak
left = np.fromfile(sys.argv[1], "<f4").reshape(-1, 2)[FROM:, 0]
peak = left[:ROWS * WIDE * STEP].reshape(-1, STEP).max(1)
pic = np.roll(peak.reshape(ROWS, WIDE), SHIFT, axis=1)[:, ::-1]
icon = np.asarray(Image.open("sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png").convert("RGB"))[..., 0]   # its red channel

fig = plt.figure(figsize=(11, 4.6), dpi=130, facecolor="white")
g = fig.add_gridspec(2, 3, height_ratios=(5, 1), width_ratios=(1.15, 1, 1), hspace=.12, wspace=.08, left=.065, right=.99, top=.9, bottom=.09)
n = 14; first = 60 * RATE // STEP                       # a stretch 60 seconds in
w = left[first * STEP:(first + n) * STEP]; p = peak[first:first + n]
a = fig.add_subplot(g[0, 0]); a.plot(np.arange(len(w)) / STEP, w, color="#2a5d9f", lw=1.3)
a.plot([w[i * STEP:(i + 1) * STEP].argmax() / STEP + i for i in range(n)], p, "o", color="#d1495b", ms=5)
a.vlines(range(n + 1), w.min(), w.max(), color="#d1495b", lw=.4, alpha=.5)
a.axhline(0, color="#999", lw=.8); a.set_xlim(0, n); a.set_xticks([]); a.set_ylabel("height of the wave"); a.spines[["top", "right", "bottom"]].set_visible(False)
a.set_title(f"1. The sound, {n * STEP / RATE:.3f} seconds of it", loc="left", fontsize=11)
b = fig.add_subplot(g[1, 0]); b.imshow(p[None], cmap="gray_r", vmin=0, vmax=TOP, aspect="auto", extent=(0, n, 0, 1)); b.set_xticks(range(n + 1), []); b.set_yticks([]); b.grid(axis="x", color="#d1495b", lw=.6)
b.set_xlabel("each peak becomes one pixel; higher is darker", fontsize=10)
for k, (im, t, m, top) in enumerate(((pic, "2. The first three minutes", "gray_r", TOP), (icon, "3. The Hearthstone icon, in gray", "gray", 255))):
    c = fig.add_subplot(g[:, k + 1]); c.imshow(im, cmap=m, vmin=0, vmax=top, interpolation="nearest" if k == 0 else "antialiased"); c.set_xticks([]); c.set_yticks([]); c.set_title(t, loc="left", fontsize=11)
fig.savefig("analysis/lock-page/sound-picture.png")
print("peaks:", p.round(2), "| rows run", WIDE * STEP / RATE, "s each,", ROWS * WIDE * STEP / RATE, "s in all")
