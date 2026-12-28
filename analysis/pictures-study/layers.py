"""Look for pictures laced together pixel by pixel: sharp peaks in the fine-grained 2D spectrum. Usage: layers.py GALLERY.npz"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *
g = np.load(sys.argv[1])
for n in g.files:
    a = g[n].astype(np.float32).max(-1)
    if min(a.shape) < 64: continue
    a = np.minimum(a, 80); a = a - a.mean(); h, w = a.shape
    F = np.abs(np.fft.rfft2(a * np.hanning(h)[:, None] * np.hanning(w))) ** 2
    fy, fx = np.abs(np.fft.fftfreq(h))[:, None], np.fft.rfftfreq(w)[None]; hi = np.maximum(fy, fx) > .2
    bg = np.median(F[hi]); G = np.where(hi, F / bg, 0); out = []
    for _ in range(5):
        i, j = np.unravel_index(G.argmax(), G.shape); out.append(f"({np.fft.fftfreq(h)[i]:+.3f},{fx[0, j]:.3f}):{G[i, j]:.0f}")
        ii = (np.arange(-3, 4) + i) % h; G[np.ix_(ii, np.arange(max(0, j - 3), min(G.shape[1], j + 4)))] = 0
        G[np.ix_((-ii) % h, np.arange(max(0, j - 3), min(G.shape[1], j + 4)))] = 0
    print(f"{n:18s}", " ".join(out))
