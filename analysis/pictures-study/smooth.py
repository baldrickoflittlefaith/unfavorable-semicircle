"""Render, then despeckle (3x3 or larger median per channel) and enlarge. Usage: smooth.py -w W -o OUT [--med K] [--crop X,Y,W,H] [--zoom N] [--blur S] FILE..."""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *
a = argparse.ArgumentParser(); a.add_argument("files", nargs="+"); a.add_argument("-w", type=float, required=True); a.add_argument("-o", required=True)
a.add_argument("--med", type=int, default=3); a.add_argument("--crop"); a.add_argument("--zoom", type=float, default=2); a.add_argument("--blur", type=float, default=0)
a.add_argument("--lo", type=float, default=1); a.add_argument("--hi", type=float, default=99); a = a.parse_args()
im = wrap(load(a.files), a.w)
if a.crop: x, y, w, h = map(int, a.crop.split(",")); im = im[y:y + h, x:x + w]
k = a.med
if k > 1:
    p = np.pad(im, ((k // 2, k // 2), (k // 2, k // 2), (0, 0)), mode="edge")
    im = np.median(np.lib.stride_tricks.sliding_window_view(p, (k, k), axis=(0, 1)), axis=(-1, -2))
if a.blur: im = np.stack([blur(im[..., c], a.blur) for c in range(3)], -1)
print(save(levels(im, a.lo, a.hi), a.o, a.zoom, smooth=True))
