"""Shared parts: the picture and the candidate pixels, in the order of sending."""
import os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
def picture():
    raw = np.fromfile(ROOT + "/viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3)
    return raw[:, [c for c in range(750) if c % 15 != 8]].astype(int)
def candidates():
    "name: (colours, row of each pixel)"
    p = picture(); r, c = np.mgrid[1:701, 1:701]; hi, lo = p.max(2), p.min(2)
    m = dict(A_dark_bands=(r >= 630) & (r <= 699), B_lines=np.isin(r, (325, 326, 628, 629)),
             C_rectangle=(r >= 39) & (r <= 138) & (c >= 35) & (c <= 152) & (hi <= 215),
             D_bottom_panel=(r >= 327) & (r <= 627) & (hi >= 30) & (lo <= 200))
    return {k: (p[v], r[v]) for k, v in m.items()}
