"""lib7.py : a sound as a row of bytes through a pulse that is FITTED on known bytes (part 3 of CHECKS.txt). Used by the other programs here."""
import sys, os, numpy as np; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, "..", "clean-left"))
from lib import left, video, FS
PH = 8; LAG = 90; FLOOR = 1.2                                                # clean-left: 0.8; 7 for the sounds at 200 a second (CHECKS.txt)
B = np.loadtxt(os.path.join(H_, "..", "clean-left", "bytes.txt"))
ODD = np.array([(p - 701) % 767 for p in [*range(27, 28), 30, 33, 36, 39, 40, 41, 42, 43, 46, 694, 697, 700]])   # places of the unexplained bytes, counted from character 1
def grid(x, s, rate, n, first=0):
    """heights + 128 at PH places a value, n values from value `first`; s = second of value 0"""
    t = (s + (first + np.arange(n)[:, None] + np.arange(PH)[None] / PH) / rate) * FS; i = np.arange(len(x)); return np.interp(t, i, x) + 128
def rows(v, L=LAG):
    """v with L values of context on both sides -> design rows, one for each inner value"""
    return np.lib.stride_tricks.sliding_window_view(v, 2 * L + 1)[:, ::-1]
def fit(vs, ys, L=LAG, ridge=1e-3, base=None):
    """pulse from known bytes: vs with L context on both sides, ys (n x PH). Samples at the floor count only if the model rises over it.
    The pulse is base + a correction, and the ridge pulls the correction to 0."""
    X = np.concatenate([rows(v, L) for v in vs]); X = np.c_[X, np.ones(len(X))]; Y = np.concatenate(ys); P = np.zeros((PH, 2 * L + 2)); res = 0; cnt = 0; base = ideal(L=L) if base is None else base
    for p in range(PH):
        y = Y[:, p]; use = y > FLOOR
        for _ in range(6):
            A = X[use]; h = base[p] + np.linalg.solve(A.T @ A + ridge * len(A) * np.diag(np.r_[np.ones(2 * L + 1), 0]), A.T @ (y[use] - A @ base[p])); m = X @ h; new = (y > FLOOR) | (m > FLOOR + .3)
            if (new == use).all(): break
            use = new
        P[p] = h; e = np.where(y > FLOOR, m - y, np.maximum(m - FLOOR, 0)); res += (e ** 2).sum(); cnt += len(e)
    return P, np.sqrt(res / cnt)
def ideal(cut=.9545, L=LAG):
    k = np.arange(-L, L + 1); return np.array([np.r_[cut * np.sinc(cut * (k + p / PH)), 0.] for p in range(PH)])
def system(P, n, loop=False, ctx=None):
    """matrix from n unknown bytes to n x PH samples, and the part made by known context (L before, L after)"""
    L = (P.shape[1] - 2) // 2; A = np.zeros((PH, n, n)); c = np.zeros((PH, n)) + P[:, -1:]
    for p in range(PH):
        for j in range(-L, L + 1):
            h = P[p, j + L]; k = np.arange(n) - j; ok = (k >= 0) & (k < n)
            if loop: np.add.at(A[p], (np.arange(n), k % n), h)
            else:
                A[p, np.arange(n)[ok], k[ok]] += h
                if ctx is not None: a, b = ctx; full = np.r_[a, np.zeros(n), b]; c[p] += h * full[k + L]
    return A, c
def solve(P, Y, held={}, loop=False, ctx=None, ridge=1e-5, prior=60.):
    """Y: n x PH. Free bytes by least squares, floor one-sided. Returns bytes, spread for unit noise, misfit"""
    n = len(Y); A, c = system(P, n, loop, ctx); A = A.reshape(PH * n, n); y = (Y.T - c).reshape(-1); q = np.zeros(n); F = np.ones(n, bool)
    for i, t in held.items(): q[i] = t; F[i] = False
    y0 = Y.T.reshape(-1); r = y - A @ q; Bm = A[:, F]; use = y0 > FLOOR
    for _ in range(10):
        G = Bm[use].T @ Bm[use] + ridge * np.eye(F.sum()); w = np.linalg.solve(G, Bm[use].T @ r[use] + ridge * prior); m = Bm @ w - r; new = (y0 > FLOOR) | (m + y0 > FLOOR + .3)
        if (new == use).all(): break
        use = new
    q[F] = w; sd = np.zeros(n); sd[F] = np.sqrt(np.diag(np.linalg.inv(G))); e = np.where(y0 > FLOOR, m, np.maximum(m + y0 - FLOOR, 0)); return q, sd, np.sqrt((e ** 2).mean())
