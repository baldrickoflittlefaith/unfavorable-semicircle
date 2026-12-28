"""Shared: frames of BREADTH 0, calculated corners, any-colour score."""
import numpy as np, sys; sys.dont_write_bytecode = True; sys.path.insert(0, "analysis/breadth-point"); _a = sys.argv; sys.argv = [_a[0], "."]
from spin import frames, END, STEP, L; sys.argv = _a
CEN = np.array([111.2, 107., 109.]); C = np.load("analysis/breadth-steps/real.npz")["C"]; P, g, c = frames(0); k = g - 1; band = k // 16; st = k % 16
LIM = np.searchsorted(k, np.arange(0, band.max() + 2) * 16); T_ = 2 * np.pi * (st + STEP[c]) / 16
def turn(e, t):
    """e (..., n, 3) at step 0, t (n) -> turned"""
    co, s = np.cos(t), np.sin(t); return np.stack([co * e[..., 0] - s * e[..., 1], s * e[..., 0] + co * e[..., 1], np.broadcast_to(e[..., 2], np.broadcast_shapes(e.shape[:-1], t.shape))], -1)
def pred(b, edges, flip=False):
    """calculated x, y, z (levels) of every frame of band b for each edge in edges -> (edges, frames, 3)"""
    u, v = LIM[b], LIM[b + 1]; en = END[c[u:v]]; en = 1 - en if flip else en; return turn(C[edges][:, en], T_[u:v]) + CEN
