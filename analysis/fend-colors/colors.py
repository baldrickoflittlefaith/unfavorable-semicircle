"""The colors' answer for each loose piece, and the settings.  Used by practice.py, gate.py and fend.py. Method in CHECKS.txt"""
from plant import *; import decide
SCORES = [(own, r, near) for own in (1.5, 2.2) for r in (1.107, 1.66) for near in (False, True)]
def scores(C, m):
    """for the eight scores: number of own squares and share met, for each piece"""
    w = np.where(~C.kept)[0]; M = cKDTree(C.X[C.kept]); L = cKDTree(C.X[w]); away = M.query(C.X[w])[0]; near = L.query(m, distance_upper_bound=4)[0] < M.query(m, distance_upper_bound=4)[0]; d = [cKDTree(m).query(C.X[w])[0], cKDTree(m[near]).query(C.X[w])[0]]; o = []
    for own, r, k in SCORES: a = away > own; n = np.bincount(C.piece[w][a], minlength=C.n); o.append((n, np.bincount(C.piece[w][a & (d[k] < r)], minlength=C.n) / np.maximum(n, 1)))
    return o
def listed(W, name, factor):
    """middles of the sent squares with the added error of the list; None for FEND"""
    Z = np.load(f"{W}/{name}-sent.npz"); c = Z["c"][CH:].astype(float); e = np.random.default_rng(int(Z["seed"]) + 2000).normal(0, 1, c.shape) * SD(W) * factor; return np.rint(c + e).reshape(-1, 3, 3).mean(1), Z
def answer(n, h, lo, hi): return np.where((n < 5) | ((h > lo) & (h < hi)), -1, (h >= hi).astype(int))
def pieces(C): return (np.arange(C.n) < C.n5) & (C.size >= 20)
