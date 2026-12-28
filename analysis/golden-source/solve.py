"""solve.py : least squares for values from 0 to 255 under a long joining filter, with the start allowed to move slowly. Used by read2.py"""
import numpy as np
def kernel(d, cut, W):
    return np.sinc(cut*d)*cut*np.where(np.abs(d) < W, np.cos(np.pi*d/(2*W))**2, 0)
def bounded(H, b, top=255.):
    v = np.zeros(len(b)); st = np.zeros(len(b), int)
    for i in range(80):
        F = st == 0; v = np.where(st > 0, top, 0.)
        if F.any(): v[F] = np.linalg.solve(H[np.ix_(F, F)], b[F]-H[np.ix_(F, ~F)]@v[~F])
        g = H@v-b; new = np.where(F, np.where(v < 0, -1, np.where(v > top, 1, 0)), np.where((st < 0) & (g < 0) | (st > 0) & (g > 0), 0, st))
        if (new == st).all(): break
        st = new
    return np.clip(v, 0, top)
def fit(y, pos, n, cut, W, pull=.03, aim=None, w=None, rounds=5, pad=None):
    """y: heights in bytes; pos: their places in values, 0 to n. Returns values from -pad to n+pad, rms misfit, model."""
    pad = pad or 12; k = np.arange(-pad, n+pad); A = kernel(pos[:, None]-k[None], cut, W); lo = y < .8; hi = y > 254.2; use = ~(lo | hi); aim = np.zeros(len(k)) if aim is None else aim; w = np.full(len(k), pull) if w is None else w
    for _ in range(rounds):
        H = A[use].T@A[use]; H[np.diag_indices(len(k))] += w**2; v = bounded(H, A[use].T@y[use]+w**2*aim); m = A@v; new = ~(lo | hi) | (lo & (m > 1)) | (hi & (m < 254))
        if (new == use).all(): break
        use = new
    e = np.where(lo, np.maximum(m-1, 0), np.where(hi, np.minimum(m-254, 0), m-y)); return v, np.sqrt((e[(pos > 5) & (pos < n-5)]**2).mean()), m
