"""Halving order in any turn of the cube.   halving.py NAME... > halving.txt"""
import sys, numpy as np, numba as nb; from data import *
@nb.njit
def wrong(P, a, b, q, mir, side, lo_hi, depth):
    """P: n x 3 (middle taken off). q: quaternion. a < b: pairs of places in the list"""
    w, x, y, z = q / np.sqrt((q * q).sum()); R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    if mir: R[0] = -R[0]
    n = len(P); U = np.empty((n, 3)); lo = np.full(3, 1e9); hi = np.full(3, -1e9)
    for i in range(n):
        for c in range(3):
            v = R[c, 0] * P[i, 0] + R[c, 1] * P[i, 1] + R[c, 2] * P[i, 2]; U[i, c] = v
            if v < lo[c]: lo[c] = v
            if v > hi[c]: hi[c] = v
    s = side * (hi - lo).max(); m = (hi + lo) / 2; g = 1 << depth; bad = 0; code = np.empty(n, np.int64)
    for i in range(n):
        k = 0; v0 = min(max(int((U[i, 0] - m[0] + s / 2) / s * g), 0), g - 1); v1 = min(max(int((U[i, 1] - m[1] + s / 2) / s * g), 0), g - 1); v2 = min(max(int((U[i, 2] - m[2] + s / 2) / s * g), 0), g - 1)
        for t in range(depth - 1, -1, -1): k = k * 8 + ((v0 >> t & 1) * 4 + (v1 >> t & 1) * 2 + (v2 >> t & 1))
        code[i] = k
    t = 0.
    for i in range(len(a)): t += 1. if code[a[i]] > code[b[i]] else (.5 if code[a[i]] == code[b[i]] else 0.)
    return t / len(a)
@nb.njit
def climb(P, a, b, q, mir, side, steps, seed, depth):
    np.random.seed(seed); best = wrong(P, a, b, q, mir, side, 0, depth); w = .15
    for _ in range(steps):
        q2 = q + np.random.normal(0, w, 4); s2 = min(max(side + np.random.normal(0, w * .7), 1.), 2.); v = wrong(P, a, b, q2, mir, s2, 0, depth)
        if v < best: best = v; q = q2 / np.sqrt((q2 * q2).sum()); side = s2; w = min(w * 1.5, .3)
        else: w = max(w * .97, .004)
    return best, q, side
def search(P, starts=30000, top=40, seed=1, depth=5):
    r = np.random.default_rng(seed); P = P - P.mean(0); sub = np.sort(r.choice(len(P), min(3000, len(P)), replace=False)); Q = np.ascontiguousarray(P[sub]); n = len(Q); i, j = r.integers(0, n, (2, 6000)); a, b = np.minimum(i, j), np.maximum(i, j); k = a < b; a, b = a[k], b[k]
    q = r.normal(size=(starts, 4)); mir = r.random(starts) < .5; sd = r.uniform(1, 2, starts); s = np.array([wrong(Q, a, b, q[t], mir[t], sd[t], 0, depth) for t in range(starts)]); o = np.argsort(s)[:top]
    B = min((climb(Q, a, b, q[t], mir[t], sd[t], 600, int(t), depth) + (bool(mir[t]),) for t in o), key=lambda x: x[0])
    ia, jb = r.integers(0, len(P), (2, 60000)); ia, jb = np.minimum(ia, jb), np.maximum(ia, jb); k = ia < jb; P = np.ascontiguousarray(P); fresh = wrong(P, ia[k], jb[k], B[1], B[3], B[2], 0, depth); flat = min((wrong(P, ia[k], jb[k], np.array([1., 0, 0, 0]) if not t else np.array(t, float), mm, s2, 0, depth), s2) for t in (0, (1, 1, 1, 1), (1, -1, -1, -1), (1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)) for mm in (False, True) for s2 in np.linspace(1, 2, 21))
    return fresh, B[1], B[2], B[3], flat
if __name__ == "__main__":
    r = np.random.default_rng(8)
    for name in sys.argv[1:]:
        T = load(name); 
        for nm, X in [(name, T)] + ([(f"  runs of {m} shuffled, {t+1}", runs(T, m, r)) for m in (1024, 256) for t in range(3)] if name in ("diagonal", "v-remesh") else []):
            f, q, s, m, fl = search(X.mean(1)); print(f"{nm:30s} W {f:.3f} | cube's side {s:.2f} times the extent, mirrored {m}, turn {np.round(q, 3).tolist()} | along the colour axes, best of 18 ways and 21 sizes {fl[0]:.3f}", flush=True)
