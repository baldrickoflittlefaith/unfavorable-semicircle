"""The path of CHECKS.txt: which unbroken run of the second pass belongs to which lead.  import only"""
import os, sys, numpy as np, numba as nb
W = os.environ["WORK"]; LONG = 60; NB = 17; T4 = np.array([.6, 2.2, 2.2], np.float32); sys.path.insert(0, "analysis/diagonal-shape")
def load(name): return np.load(f"{W}/yuv-{name}.npy").reshape(-1, 3, 3).astype(np.float32)
@nb.njit
def kind(l): return 0 if l < 1 else 1 if l < 2 else 2 if l < 4 else 3
@nb.njit
def link(A, B, TB, free):
    """weight of the best shared side of triangles A and B, run through in opposite directions; TB: length class x channel x difference"""
    m = free
    for i in range(3):
        a, b = A[i], A[(i + 1) % 3]
        for j in range(3):
            c, d = B[(j + 1) % 3], B[j]; k = kind((abs(a[0] - b[0]) * 2 + abs(a[1] - b[1]) + abs(a[2] - b[2]) + abs(c[0] - d[0]) * 2 + abs(c[1] - d[1]) + abs(c[2] - d[2])) / 2); s = 0.
            for q in range(3): s += TB[k, q, min(NB - 1, int(abs(a[q] - c[q]) * 4 + .5))] + TB[k, q, min(NB - 1, int(abs(b[q] - d[q]) * 4 + .5))]
            if s > m: m = s
    return m
@nb.njit
def coarse(Z, F, hid):
    """first path, from the middles of the triangles and equal corners (blocks.py of analysis/diagonal-mesh); it only sets where the second path looks. -> start of each run"""
    n = len(Z) - F; best = np.full(F, -1e18); cur = np.empty(F); back = np.zeros((n, F), np.uint8); M = np.empty((len(Z), 3), np.float32)
    for i in range(len(Z)):
        for c in range(3): M[i, c] = (Z[i, 0, c] + Z[i, 1, c] + Z[i, 2, c]) / 3
    best[:] = 0
    for f in range(F): best[f] = -.02 * f
    arg = np.zeros((n, F), np.int32)
    for j in range(n):
        m = -1e18; a = 0
        for f in range(F):
            if best[f] > m: m = best[f]; a = f
            d = 0.
            for c in range(3): x = M[f, c] - M[F + j, c]; d += x * x
            s = 0.
            if hid[f]: s = .3
            elif d < 64:
                e = 0
                for p in range(3):
                    for q in range(3):
                        if abs(Z[f, p, 0] - Z[F + j, q, 0]) <= 1 and abs(Z[f, p, 1] - Z[F + j, q, 1]) <= 1 and abs(Z[f, p, 2] - Z[F + j, q, 2]) <= 1: e += 1; break
                s = 1 - np.sqrt(d) / 8 + .5 * min(e, 2)
            cur[f] = m + s; arg[j, f] = a
        best[:] = cur
    f = int(np.argmax(best)); st = np.zeros(F + 1, np.int32); st[F] = n; own = np.zeros(n, np.int32)
    for j in range(n - 1, -1, -1): own[j] = f; f = arg[j, f]
    for f in range(F): st[f] = np.searchsorted(own, f)
    return st
@nb.njit
def root(par, x):                                                               # turn a tree of the forest so that x is its root
    y, last, lw = x, -1, 0.
    while y >= 0: z = par[y]; par[y] = last; last = y; y = z
@nb.njit
def solve(X, F, st, hid, TB, free, lead, B):
    """best path. st: where to look, +-B. -> total, start of each run"""
    n = len(X) - F; K = 2 * B + 1; ND = np.zeros((n, LONG), np.int32); NW = np.zeros((n, LONG)); NN = np.zeros(n, np.int32)        # for each triangle: the earlier ones with a likely shared side
    for j in range(n):
        for d in range(1, min(LONG, j + 1)):
            m = link(X[F + j - d], X[F + j], TB, free)
            if m > free: ND[j, NN[j]] = d; NW[j, NN[j]] = m; NN[j] += 1
    best = np.full((F + 1, K), -1e18); back = np.zeros((F + 1, K), np.int32); best[0, B] = 0; LW = np.empty(K + LONG + 2); par = np.empty(LONG + 2, np.int32); ed = np.zeros((LONG + 2, LONG + 2))
    for f in range(F):
        l0, l1 = st[f] - B, st[f + 1] - B
        for x in range(K + LONG): j = l0 + x; LW[x] = free if hid[f] or j < 0 or j >= n else link(X[f], X[F + j], TB, free)
        for x in range(K):
            v = best[f, x]; a = l0 + x
            if v < -1e17 or a < 0: continue
            top = 0.; total = 0.; par[0] = -1; joins = 0                          # node 0 = lead, node k = triangle a+k-1; the heaviest forest, each gap costs "free"
            for k in range(LONG):
                b = a + k
                if b > n: break
                if k:
                    j = b - 1; par[k] = -1
                    for q in range(-1, NN[j]):
                        if q < 0:
                            u = 0; m = LW[x + k - 1]
                            if m <= free: continue
                        else:
                            u = k - ND[j, q]; m = NW[j, q]
                            if u < 1: break
                        root(par, k); y = u; low = 1e18; at = -1
                        while par[y] >= 0:
                            if ed[y, par[y]] < low: low = ed[y, par[y]]; at = y
                            y = par[y]
                        if y == k:
                            if low >= m: continue
                            par[at] = -1; total -= low; joins -= 1
                        root(par, u); par[u] = k; ed[u, k] = m; ed[k, u] = m; total += m; joins += 1
                w = total + free * (k - joins) + (lead - free if hid[f] and k else 0.)
                if w > top: top = w
                y = b - l1
                if 0 <= y < K and v + w > best[f + 1, y]: best[f + 1, y] = v + w; back[f + 1, y] = a
                if w < top - 30: break
    o = np.zeros(F + 1, np.int32); o[F] = n; t = best[F, B]
    if t < -1e17: return t, o
    for f in range(F, 0, -1): o[f - 1] = back[f, o[f] - (st[f] - B)]
    return t, o
def run(X, F, w, hid=None, B=60):
    """w: weights (TB, free, lead)"""
    hid = np.zeros(F, bool) if hid is None else hid; st = coarse(X / T4, F, hid); t, o = solve(X, F, st, hid, w[0], w[1], w[2], B)
    if t < -1e17:                                                               # no way near the rough path (backward and shuffled lists): at most 50 triangles a face
        for f in range(F): st[f + 1] = min(st[f + 1], st[f] + 50)
        st[F] = len(X) - F
        for f in range(F - 1, -1, -1): st[f] = max(st[f], st[f + 1] - 50)
        t, o = solve(X, F, st, hid, w[0], w[1], w[2], B); assert t > -1e17
    return t, o
def starts(true, F): return np.searchsorted(true, np.arange(F + 1))
def right(o, s): return float(((o[:-1] == s[:-1]) & (o[1:] == s[1:])).mean())
