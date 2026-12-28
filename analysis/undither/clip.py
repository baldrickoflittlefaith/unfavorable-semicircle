"""M5: where the density of dots reaches 0 or 1.   PY -B analysis/undither/clip.py > analysis/undither/clip.txt"""
import sys; sys.path.insert(0, "analysis/undither")
import numpy as np, panels
from scipy.ndimage import distance_transform_edt, label
from scipy.signal import fftconvolve
r = 5; y_, x_ = np.mgrid[-r:r + 1, -r:r + 1]; disc = (y_ ** 2 + x_ ** 2 <= r * r).astype(float); print("disc of", int(disc.sum()), "places")
for n, p in panels.everything().items():
    y, C = p["y"], p["C"]; m = y >= 0; N = np.rint(fftconvolve(m.astype(float), disc, "same")); ok = N >= .2 * disc.sum(); hi = C.max(); print(f"{n}: places under a disc, middle value {np.median(N[ok]):.0f}")
    for c, w in enumerate(("red", "green", "blue")):
        L = (np.maximum(y, 0)[..., None] == np.flatnonzero(C[:, c] > 40)).any(2) & m; full = (np.maximum(y, 0)[..., None] == np.flatnonzero(C[:, c] >= 200)).any(2) & m
        n1 = np.rint(fftconvolve(full.astype(float), disc, "same")); n0 = np.rint(fftconvolve(L.astype(float), disc, "same")); print(f"    {w:5s}: discs of full dots only {100 * ((n1 == N) & ok).sum() / ok.sum():.2f}%, highest share of full dots {(n1 / np.maximum(N, 1))[ok].max():.2f}; discs without a dot {100 * ((n0 == 0) & ok).sum() / ok.sum():.1f}%")
    lit = (y > 0); d = distance_transform_edt(~lit); i = np.unravel_index(d.argmax(), d.shape); R = d.max(); yy, xx = np.ogrid[:y.shape[0], :y.shape[1]]; k = (m & ((yy - i[0]) ** 2 + (xx - i[1]) ** 2 < R * R)).sum(); print(f"    largest empty circle: radius {R:.0f}, {k} usable places, so its shade is under {3 / k * 255:.1f} of 255 if one circle had been chosen beforehand")
