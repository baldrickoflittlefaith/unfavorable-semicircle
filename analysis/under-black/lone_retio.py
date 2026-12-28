"""LONE against the empty pause of RETIO (test in CHECKS.txt). python3 analysis/under-black/lone_retio.py OUT.png   from the project folder"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import binary_dilation
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from under import frames
import measure as M
get = lambda p: np.concatenate([y for y, _, _ in frames(p)]).astype(float)
L, R = get("one-offs/second-channel/LONE-k_HC_6gdnxk.webm"), get("one-offs/second-channel/RETIO-80pIrtSdFsU.webm"); empty = R[5171:5282].mean(0)
key = [0, 156, 312, 394, 476, 632, 788, 871, 954, 1110, 1266, 1349, 1431, 1587, 1743, 1826, 1909, 2065, 2221, 2304, 2386, len(L)]; G = np.array([L[a:b].mean(0) for a, b in zip(key, key[1:])])
mark = np.maximum(G - 16, 0).mean(0) >= 3; mark[:2] = False; far = ~binary_dilation(mark, np.ones((3, 3))); row = lambda X: np.array([X[i][far[i]].mean() for i in range(16)])
print("empty pause, rows:", empty.mean(1).round(1), "\nLONE away from marks:", row(G.mean(0)).round(1), f"\nlikeness of the two profiles {np.corrcoef(empty.mean(1), row(G.mean(0)))[0, 1]:.2f}; rows 2 to 15 only {np.corrcoef(empty.mean(1)[2:], row(G.mean(0))[2:])[0, 1]:.2f}")
al = lambda X, k: np.mean([M.corr(X[i][k], X[j][k]) for i in range(1, 21) for j in range(i)])
D = G - empty; own = G - np.array([[r] * 16 for r in row(G.mean(0))]); inner = far.copy(); inner[:2] = False
for n, X in (("levels as they are", G), ("less the empty frame", D), ("less LONE's own row averages", own)): print(f"{n}: 21 stretches alike {al(X, far):.2f} away from marks ({far.sum()} places), {al(X, inner):.2f} without the top two rows, {al(X, ~far):.2f} at and beside the marks")
s = 260; F = ImageFont.load_default(size=14); W = Image.new("RGB", (4 * (s + 10), s + 26), (12, 12, 12)); d = ImageDraw.Draw(W)
def show(X, j, t, z=4):
    c = np.zeros((16, 16, 3)); c[..., 1] = c[..., 2] = np.clip(-X / z, 0, 1) * 230; c[..., 0] = np.clip(X / z, 0, 1) * 240; c[..., 1] += np.clip(X / z, 0, 1) * 160; W.paste(Image.fromarray(c.clip(0, 255).astype(np.uint8)).resize((s, s), Image.NEAREST), (j * (s + 10), 26)); d.text((j * (s + 10) + 4, 5), t, fill=(225, 225, 225), font=F)
show(G.mean(0) - 16, 0, "LONE, average, against level 16"); show(empty - 16, 1, "RETIO's empty pause"); show(D.mean(0), 2, "LONE less the pause"); show(np.where(far, own.mean(0), 0), 3, "less own rows, away from marks"); W.save(sys.argv[1])
