"""Wrap samples into a picture. Usage: render.py -w WIDTH -o OUT.png FILE...
--zoom N  --blur S  --grey  --channels (R,G,B side by side)  --joint (same levels for all channels)
--start N  --rows N  --lo/--hi percentiles  --by-columns (transpose)"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pic import load, wrap, levels, blur, save

a = argparse.ArgumentParser(); a.add_argument("files", nargs="+"); a.add_argument("-w", type=float, required=True); a.add_argument("-o", required=True)
a.add_argument("--zoom", type=float, default=1); a.add_argument("--blur", type=float, default=0); a.add_argument("--grey", action="store_true")
a.add_argument("--channels", action="store_true"); a.add_argument("--joint", action="store_true"); a.add_argument("--start", type=float, default=0)
a.add_argument("--rows", type=int); a.add_argument("--lo", type=float, default=1); a.add_argument("--hi", type=float, default=99)
a.add_argument("--by-columns", action="store_true"); a = a.parse_args()
im = wrap(load(a.files), a.w, a.start, a.rows)
if a.by_columns: im = im.swapaxes(0, 1)
if a.blur: im = np.stack([blur(im[..., c], a.blur) for c in range(3)], -1)
if a.grey: im = im.mean(-1, keepdims=True).repeat(3, -1)
im = levels(im, a.lo, a.hi, not a.joint)
if a.channels: im = np.concatenate([im[..., c] for c in range(3)], 1)
print(a.o, save(im, a.o, a.zoom))
