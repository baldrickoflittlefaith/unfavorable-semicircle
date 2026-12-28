"""Wrap videos made faster than 30 frames/s, whose missing frames leave holes: put each stored frame at its original
position in a W-wide grid and fill holes from the left/right neighbour. Usage: expand.py F W OUT.png ZOOM FILE..."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *


def expand(px, ratio, w, h=None):
    pos = np.floor((np.arange(len(px)) + .5) / ratio).astype(int)
    n = h * w if h else int(np.ceil(len(px) / ratio / w)) * w
    g = np.full((n, 3), np.nan, np.float32); ok = pos < n; g[pos[ok]] = px[ok]
    hole = np.isnan(g[:, 0]); i = np.arange(n); last = np.maximum.accumulate(np.where(hole, 0, i)); g = g[last]
    return np.nan_to_num(g).reshape(-1, w, 3), hole.reshape(-1, w)


if __name__ == "__main__":
    f, w, out, zoom = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4])
    px = load(sys.argv[5:]); im, hole = expand(px, 30 / f, w)
    print(im.shape, "missing", round(float(hole.mean()), 3), save(levels(im), out, zoom))
