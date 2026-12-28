"""E2b: lists made by us, through the score of odds.py.   nice PYTHON -B analysis/breadth-model/known.py WORK > analysis/breadth-model/known.txt"""
import numpy as np, sys; sys.path.insert(0, "analysis/breadth-model"); import odds; from odds import *
gen = np.random.default_rng(1); near = np.array([10.24, 18.21])
def made(q, f):
    """edges of the double Screw at the places of BREADTH's scored edges: corner number and edge number rise with the place, steps and radii at random, error 0.45"""
    n = len(q); m = len(f); X = np.einsum("kab,nb->kna", RX, q)
    def ends(a, b): return np.stack([a * gen.choice(near), b * gen.choice(near)]) + gen.normal(0, .45, (2, 3))
    for i, k, p in U: c = min(int(np.clip(p + gen.normal(0, .015), 0, .9999) * n), n - 1); j = gen.integers(16); E = ends(X[k, c] @ RY[j].T, X[k + 1, c] @ RY[j].T); ua[i] = (np.einsum("jba,b->ja", RY, E[0]), np.einsum("jba,b->ja", RY, E[1]))
    for i, p in S: c = f[min(int(np.clip(p + gen.normal(0, .015), 0, .9999) * m), m - 1)]; R = RY[gen.integers(16)] @ RX[gen.integers(16)]; E = ends(R @ q[c[0]], R @ q[c[1]]); sa[i] = (Rall @ E[0], Rall @ E[1])
names = ("cube2", "cube3", "ico4", "uv32x16")
for t in names[:3]:
    q, f = shape(t); q = q @ POS[20].T if t[:4] == "cube" else q; made(q, f); s = {}
    for k in names: v, e = shape(k); s[k] = (max(L8(v @ M.T, 5).mean() for M in POS), max(L10(v @ M.T, e, 5).mean() for M in POS))
    print("made from", t, {k: (round(float(a), 2), round(float(b), 2)) for k, (a, b) in s.items()}, "found:", max(s, key=lambda k: s[k][0]), "/", max(s, key=lambda k: s[k][1]), flush=True)
