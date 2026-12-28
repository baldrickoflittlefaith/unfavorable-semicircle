"""Shared parts: data, scores. Used by plant.py, scan.py, draw.py, missing.py and others.py (project folder)."""
import sys, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, "analysis/frame-rule")
from rule import fast, cells, OLD, NEW
from PIL import Image
C = "viewer/composites/"; rd = lambda p: np.fromfile(C + p + ".rgb", np.uint8).reshape(-1, 3).astype(np.float32)
def place(n, F, c, N=None):
    """list for the cell that begins above c"""
    F = Fr(F); den = (30 / F).denominator; return fast(N or 10**7 if n > 1e6 else int(n * F / 30) + 50, F, c + Fr(1, 2 * den))[:n]
def pairs(k, W):
    """frames a, b with k[b] = k[a] + W"""
    j = np.searchsorted(k, k + W); ok = j < len(k); ok[ok] = k[j[ok]] == k[ok] + W; return np.flatnonzero(ok), j[ok]
def corr(a, b): a = a - a.mean(0); b = b - b.mean(0); return float(((a * b).sum(0) / np.sqrt((a * a).sum(0) * (b * b).sum(0)).clip(1e-9)).mean())
def V(xs, ks, W):
    A, B = [], []
    for x, k in zip(xs, ks): a, b = pairs(k[:len(x)], W); A.append(x[a]); B.append(x[b])
    return corr(np.concatenate(A), np.concatenate(B))
def scan(xs, F, W, lo=0, hi=3.2):
    c = cells(F, lo, hi); return c, np.array([V(xs, [place(len(x), F, e) for x in xs], W) for e in c])
B22 = lambda: np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")).reshape(-1, 3).astype(np.float32)
L22 = lambda: np.asarray(Image.open("sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).reshape(-1, 3).astype(np.float32)
def D(x, k, Q, first=0): k = k[:len(x)] + first; ok = (k >= 0) & (k < len(Q)); return np.log(3 + np.linalg.norm(x[:len(k)][ok] - Q[k[ok]], axis=1))
def cell_of(E, F): c = [e for e in cells(F, 0, 4) if e < E]; return max(c)
