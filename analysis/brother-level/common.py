"""Shared parts. Run every script from the project folder: nice PY -B analysis/brother-level/NAME.py"""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
OUT = "analysis/brother-level/"
A = np.asarray(Image.open("analysis/brother-texture/brother-exact.png").convert("RGB"))[::2, ::2].astype(np.float32); assert A.shape == (512, 512, 3)
g = A.max(2); R, C = np.mgrid[:512, :512]
def level(p, sigma=1.5):
    """L[u, v], u, v = 0..1023 (cyclic): the picture in level steps, only smoothed along v; and the raw one with NaN at places between pixels."""
    u, v = np.mgrid[:1024, :1024]; ok = (u + v) % 2 == 0
    c, r = ((u + v) // 2) % 512, ((v - u) // 2) % 512
    raw = np.where(ok, p[r, c], 0); w = gaussian_filter1d(ok.astype(float), sigma, axis=1, mode="wrap")
    return gaussian_filter1d(raw.astype(float), sigma, axis=1, mode="wrap") / w, np.where(ok, p[r, c], np.nan)
def flip(p):
    """Exchanges u and v: rows upside down turns u = c - r into c + r - 511."""
    return p[::-1]
