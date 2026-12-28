"""The list of a flat sheet in Remesh's order, and the fits. See CHECKS.txt. Work folder: rank8.npy is made on first use (about 20 seconds, 200 MB)."""
import sys, os; sys.path[:0] = ["analysis/harvest-bands", "analysis/remesh-order", "analysis/blender-remesh"]
import numpy as np, numba as nb
W = sys.argv[1]; F = W + "/rank8.npy"
if not os.path.exists(F): import rule; np.save(F, rule.remesh(8))
R = np.load(F, mmap_mode="r"); HALF = 24774144                          # ranks below HALF: the lower half of the cube without the squares on the cuts
KB = 124; P = np.array(R[0, KB]); y, z = np.nonzero((P >= 0) & (P < HALF)); o = np.argsort(P[y, z]); PY, PZ, PR = y[o].astype(np.int16), z[o].astype(np.int16), P[y, z][o].astype(np.int64)   # the whole plane in list order
Pinv = np.full((257, 257), 10 ** 9, np.int64); Pinv[PY, PZ] = np.arange(len(PY)); N = len(PY)
WR = np.array(R[1:, 124:128])                                            # ranks of the sides, blue corners 124 to 127
O0 = np.array([-10.5, -11.]); S0 = 138.
@nb.njit(cache=True)
def build(PY, PZ, PR, WR, x0, x1, z0, z1, t):
    "whole list of the lower half: red corner, green corner (halves on the sides); borders inclusive, t = height of the sides"
    n = len(PY); m = 0; A = np.empty(4 * 256 * 4 + 1, np.int64); X = np.empty(len(A)); Z = np.empty(len(A))
    for k in range(4 - t, 4):
        for c in range(z0, z1 + 1):
            for x in (x0 - 1, x1):
                r = WR[0, k, x, c]
                if 0 <= r < 24774144: A[m] = r; X[m] = x + .5; Z[m] = c; m += 1
        for c in range(x0, x1 + 1):
            for x in (z0 - 1, z1):
                r = WR[1, k, c, x]
                if 0 <= r < 24774144: A[m] = r; X[m] = c; Z[m] = x + .5; m += 1
    o = np.argsort(A[:m]); out = np.empty((n + m, 2), np.float32); j = 0; u = 0
    for i in range(n):
        if PY[i] < x0 or PY[i] > x1 or PZ[i] < z0 or PZ[i] > z1: continue
        while u < m and A[o[u]] < PR[i]: out[j, 0] = X[o[u]]; out[j, 1] = Z[o[u]]; j += 1; u += 1
        out[j, 0] = PY[i]; out[j, 1] = PZ[i]; j += 1
    while u < m: out[j, 0] = X[o[u]]; out[j, 1] = Z[o[u]]; j += 1; u += 1
    return out[:j]
def squares(p):
    "p: rows x 700 x 2 or 3 -> rows x 115 x 2 means of six pixels (first whole square), and the first pixel of each row"
    a = -np.arange(len(p)) % 6; return np.stack([p[r, a[r]:a[r] + 690].reshape(115, 6, -1).mean(1)[:, :2] for r in range(len(p))]).astype(np.float32), a
def first(r): return (r + 5) // 6                                        # number of the first whole square of row r is start + r n + first(r)
@nb.njit(cache=True)
def place(L, q, cap):
    "best run in L for one row q (in boxes): place, cost"
    n = len(L) - len(q); b = 1e18; k = 0
    for i in range(n + 1):
        s = 0.
        for j in range(0, len(q)):
            d = (L[i + j, 0] - q[j, 0]) ** 2 + (L[i + j, 1] - q[j, 1]) ** 2; s += d if d < cap else cap
            if s >= b: break
        if s < b: b = s; k = i
    return k, b / len(q)
FULL = np.stack([PY, PZ], 1).astype(np.float32)
def boxes(Q, g): return (Q - np.array(g[:2], np.float32)) * np.float32(256 / g[2])
def cube(Q):
    "origin and side: three numbers, by laying the rows on the full plane"
    def cost(g): B = boxes(Q, g); v = [place(FULL, b, 36.) for b in B]; return np.mean([c for _, c in v]) * (g[2] / 256) ** 2, [k for k, _ in v]
    g = [*O0, S0]; best = cost(g)
    for h in (1., .5, .25):
        go = True
        while go:
            go = False
            for i in range(3):
                for s in (-h, h):
                    t = list(g); t[i] += s
                    if i == 2: t[0] -= s / 2; t[1] -= s / 2
                    c = cost(t)
                    if c[0] < best[0] - 1e-9: g, best, go = t, c, True
    return g, best[0], np.array(best[1])
