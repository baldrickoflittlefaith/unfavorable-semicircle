"""Shared: the public pixels of BRILL's picture, as the videos show them, and the copy of 2022.  Run everything from the project folder."""
import io, numpy as np
from PIL import Image
D = "sources/community-wiki/docs/"; C = "viewer/composites/"
def posted(): return np.asarray(Image.open(D + "june_22_brill_composite.jpg").convert("RGB")).astype(float)
def rd(p): return np.fromfile(C + p, np.uint8).reshape(-1, 3).astype(float)
def public():
    """BRILL (rows 0-29), BRILL 49999 (0-49), BRINE (0-159), each with its mask of shown pixels"""
    z = np.load("analysis/layout/tab.npz", allow_pickle=True); s = (z["season"] == 99) & (z["num"] < 30000)
    B = np.zeros((30000, 3)); kB = np.zeros(30000, bool); B[z["num"][s]] = z["rgb"][s]; kB[z["num"][s]] = 1
    b = rd("one-offs/brill-49999-long.rgb"); i = np.floor(np.arange(len(b)) * 19 / 15 + 1 / 3 + 1e-6).astype(int); b, i = b[i < 50000], i[i < 50000]
    L = np.zeros((50000, 3)); kL = np.zeros(50000, bool); L[i] = b; kL[i] = 1
    N = np.zeros((160000, 3)); kN = np.zeros(160000, bool)
    for v in range(16):
        x = rd(f"brine/{v}.rgb"); j = np.floor(np.arange(len(x)) * 10001 / 5407 - 11 / 6).astype(int); m = (j >= 0) & (j < 10000)
        N[v * 10000 + j[m]] = x[m]; kN[v * 10000 + j[m]] = 1
    return (B.reshape(30, 1000, 3), kB.reshape(30, 1000)), (L.reshape(50, 1000, 3), kL.reshape(50, 1000)), (N.reshape(160, 1000, 3), kN.reshape(160, 1000))
def jpeg(x, q=85):
    b = io.BytesIO(); Image.fromarray(np.clip(np.rint(x), 0, 255).astype(np.uint8)).save(b, "JPEG", quality=q, subsampling=2, progressive=True)
    return np.asarray(Image.open(b).convert("RGB")).astype(float)
def cor(a, b): return np.corrcoef(np.ravel(a), np.ravel(b))[0, 1]
def luma(x): return x @ np.array([.299, .587, .114])
F4 = 4 / 17.647
def steps(Y, ax, T):
    """share of places where brightness changes by more than T, for each gap between columns (ax 1) or rows (ax 0)"""
    d = np.abs(np.diff(Y, axis=ax)) > T; return d.mean(0 if ax == 1 else 1)
def even(v): return v - np.convolve(np.pad(v, 15, "reflect"), np.ones(31) / 31, "valid")
def wave(v, f, first=0):
    """strength over chance and phase (degrees) of the wave of frequency f in list v, whose first gap has number `first` in the picture"""
    v = even(v); v = v / v.std(); z = (v * np.exp(-2j * np.pi * f * (np.arange(len(v)) + first))).sum() / np.sqrt(len(v)); return abs(z), np.degrees(np.angle(z))
def turn(a, b): return (a - b + 180) % 360 - 180
