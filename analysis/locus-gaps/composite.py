"""Black runs in Tomas F's composite of all sixteen videos (one pixel a frame, read row by row). Needs numpy, PIL.
python3 -B analysis/locus-gaps/composite.py FOLDER_OF_NPZ > analysis/locus-gaps/results/composite.txt"""
import numpy as np, sys
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
D = sys.argv[1]
im = np.array(Image.open("sources/community-wiki/docs/LOCUS_composite.full.png")); a = im.reshape(-1, 4); see = np.flatnonzero(a[:, 3] > 0)
print("picture", im.shape, "pixels", len(a), "last pixel that is not see-through", see[-1])
n = [len(np.load(f"{D}/LOCUS-{v}.rar.npz")["t"]) for v in range(16)]; s = np.r_[0, np.cumsum(n)]; print("H.264 frames of the sixteen", n, "sum", s[-1])
b = (a[:, :3].max(1) < 60) & (a[:, 3] > 0); e = np.flatnonzero(np.diff(np.r_[0, b.astype(int), 0]))
# The order of his pixels wanders by up to about 40 places in LOCUS 0 to 13 (found after the first try), so black pixels are counted in a window instead.
W = 300
for v in range(16):
    z = np.load(f"{D}/LOCUS-{v}.rar.npz")["yuv"]; f = z[:, 0] < 40; g = np.flatnonzero(np.diff(np.r_[0, f.astype(int), 0])); x, y = g[::2], g[1::2]; j = np.argmax(y - x); p = b[s[v]:s[v + 1]]
    c = np.cumsum(np.r_[0, p]); dens = (c[W:] - c[:-W]) / W
    if y[j] - x[j] >= 60: lo, hi = x[j] - W, y[j] + W; print(f"LOCUS {v}: black frames in H.264 frames {lo} to {hi - 1}: {int(f[lo:hi].sum())}; black pixels at the same places of the picture: {int(p[lo:hi].sum())}; first and last place where 60 of 61 or more are black: {[int(q) for q in (np.flatnonzero(np.convolve(p, np.ones(61), 'same') >= 60)[[0, -1]])]}, run {x[j]} to {y[j] - 1}")
    else: print(f"LOCUS {v}: no run in the frames; most black pixels among any 300 in a row of the picture: {int(round(dens.max() * W))}")
    q = np.abs(a[s[v]:s[v + 1], :3].astype(float) @ [.299, .587, .114] - np.clip(1.164 * (z[:, 0] - 16), 0, 255)); print(f"    pixel against frame of the same number: middle difference in brightness {np.median(q):.2f} levels")
