"""Draws the pictures and cuts the clip for the page CRIMP.   python -B pictures.py CRIMP.webm Crimp_patterns.png OUTDIR   (numpy, matplotlib, Pillow, ffmpeg)"""
import sys, subprocess, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
P, SHEET, OUT = sys.argv[1:4]
run = lambda *a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", P, *a], capture_output=True, check=True).stdout
v = np.frombuffer(run("-f", "rawvideo", "-pix_fmt", "gray", "-"), "u1").reshape(-1, 50, 50).astype(float)
plt.rcParams.update({"figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "text.color": "#f3f3f1", "axes.labelcolor": "#f3f3f1", "font.family": "Noto Sans", "font.size": 25})
F = [(21, 425), (697, 996), (1268, 1385), (1500, 1673), (1781, 2001), (2265, 2527)]
def show(a, im): a.imshow(im, cmap="gray", vmin=0, vmax=255, interpolation="nearest"); a.set(xticks=[], yticks=[]); [s.set_color("#666") for s in a.spines.values()]
# 1. the frames of each stretch laid over each other: the brightest value of every pixel
f, ax = plt.subplots(2, 3, figsize=(10, 7.7))
for i, (a, (s, e)) in enumerate(zip(ax.ravel(), F)): show(a, v[s:e].max(0)); a.set_title(f"{i + 1}: {s / 30:.0f} to {e / 30:.0f} s", fontsize=25)
f.tight_layout(pad=.6); f.savefig(f"{OUT}/crimp-stretches.png", dpi=100); plt.close(f)
# 2. the same place in three rounds of 42 frames
b = 126; m = np.array([v[b + k: b + k + 1].sum() for k in range(42)]); K = sorted(np.argsort(m)[::-1][:12]); K = [K[i] for i in (0, 3, 6, 9, 11)]
f, ax = plt.subplots(3, 5, figsize=(10, 7.1))
for r in range(3):
    for c, k in enumerate(K): n = b + 42 * r + k; show(ax[r, c], v[n]); ax[r, c].set_title(str(n + 1), fontsize=25)
f.tight_layout(pad=.6); f.savefig(f"{OUT}/crimp-42.png", dpi=100); plt.close(f); print("frames shown", [b + k + 1 for k in K])
# 3. the last frames of the community's sheet
g = np.asarray(Image.open(SHEET).convert("L")).astype(float).reshape(65, 50, 42, 50).transpose(0, 2, 1, 3).reshape(-1, 50, 50); q = lambda a, b: round(float(np.corrcoef(a.ravel(), b.ravel())[0, 1]), 4)
print("sheet: frames 2701 to 2711 against sheet frame 1:", [q(g[i], g[0]) for i in range(2700, 2711)], "| against each other:", min(q(g[2700], g[i]) for i in range(2701, 2711)), "| frame 4, 7 against 1:", q(g[3], g[0]), q(g[6], g[0]), "| sheet 1 against the saved frame 1:", q(g[0], v[0]))
s = v.sum(0); print("emblem: full white in our sum at 0.2:", int((s * .2 >= 255).sum()), "of 2500")
# 4. the left channel over the first pause, quieter
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "10", "-t", "6", "-i", P, "-af", "pan=mono|c0=c0,highpass=f=20,volume=-20dB", "-b:a", "96k", f"{OUT}/left-channel.mp3"], check=True)
