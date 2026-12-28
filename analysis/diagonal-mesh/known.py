"""KNOWN ANSWERS, ALL MADE BY THIS PROJECT, not DIAGONAL: faces of our own body in the size of DIAGONAL's.   WORK=... nice PYTHON -B analysis/diagonal-mesh/known.py
made-QA, QB, QC: three corners of each square of a Remesh list (remesh.py), the middle corner sent first, second, third. made-T: both triangles of each square, one behind the other, half as many squares. made-I: irregular triangles (hull of random points), in a walk over neighbours.
A stretch that differs from place to place gives sizes that vary as in DIAGONAL. The noise is then added by send.py of analysis/diagonal-order."""
import sys, os, numpy as np; sys.path[:0] = ["analysis/blender-remesh"]
import remesh as RM; from scipy.spatial import ConvexHull
W = os.environ["WORK"]; rng = np.random.default_rng(11); BEND = .35; AX = np.array([1.25, .75, .5]); K = rng.normal(0, 1.6, (40, 3)); PH = rng.uniform(0, 6.28, 40)
bump = lambda u: 1 + .06 * np.sin(u @ K.T * 1.7 + PH).sum(1) / 3
def f(p):
    s = p.shape; q = p.reshape(-1, 3).copy(); q[:, 1] -= BEND * np.sin(2.2 * q[:, 0]); q /= AX; r = np.linalg.norm(q, axis=1) + 1e-9; u = q / r[:, None]; return (r - bump(u) * (.62 + .55 * u[:, 0] ** 2)).reshape(s[:-1])
def body(u): u = u / np.linalg.norm(u, axis=1)[:, None]; p = u * (bump(u)[:, None] * (.62 + .55 * u[:, :1] ** 2)) * AX; p[:, 1] += BEND * np.sin(2.2 * p[:, 0]); return p
B_ = body(rng.normal(size=(200000, 3))); BOX = (B_.min(0) - .002, B_.max(0) + .002)      # the extent from 200,000 points of the surface; remesh.py's own search takes minutes
def quads(n):
    best = None
    for D in (5, 6, 7):
        for sc in np.arange(.5, .991, .035):
            m = len(RM.remesh(f, D, "blocks", sc, box=BOX)[1]) if D < 6 else None
            if m is None: m = N5[round(sc, 3)] * 4 ** (D - 5)
            else: N5[round(sc, 3)] = m
            if best is None or abs(m - n) < abs(best[0] - n): best = (m, D, sc)
    V, Q, _ = RM.remesh(f, best[1], "smooth", best[2], box=BOX); print("squares", len(Q), "depth", best[1], "scale", round(best[2], 3), flush=True); return V[Q]
N5 = {}
def size(T):
    P = T.reshape(-1, 3); P = P - P.mean(0); w, v = np.linalg.eigh(np.cov(P.T)); g = P @ v[:, ::-1]; g /= g.std(0)[0]
    g = g + .75 * np.stack([np.sin(3.1 * g[:, 0] + 1) , np.sin(2.3 * g[:, 0] + 2.2 * g[:, 1]), np.sin(2.7 * g[:, 0] + .4)], 1)          # uneven stretch
    q, _ = np.linalg.qr(np.random.default_rng(3).normal(size=(3, 3))); g = g @ q; g *= np.linalg.norm([31.6, 29.9, 14.2]) / np.sqrt(g.var(0).sum()); return (g + [150, 90, 80]).reshape(T.shape)
def save(n, T): e = np.linalg.norm(T - np.roll(T, -1, 1), axis=2); print(n, len(T), "sides 10 50 90 99 in 100:", np.percentile(e, [10, 50, 90, 99]).round(1), flush=True); np.save(f"{W}/made-{n}.npy", T)
F = size(quads(14700))
for n, c in (("QA", (1, 2, 0)), ("QB", (0, 1, 2)), ("QC", (2, 0, 1))): save(n, F[:, c])
G = size(quads(7350)); save("T", G[:, [0, 1, 2, 2, 3, 0]].reshape(-1, 3, 3))
u = rng.normal(size=(7352, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
for _ in range(3):                                                    # a little more even
    from scipy.spatial import cKDTree
    d, i = cKDTree(u).query(u, 7); u = u - .25 * (u[i[:, 1:]].mean(1) - u); u /= np.linalg.norm(u, axis=1)[:, None]
h = ConvexHull(u); t = h.simplices.copy(); m = np.einsum("ij,ij->i", np.cross(u[t[:, 1]] - u[t[:, 0]], u[t[:, 2]] - u[t[:, 0]]), u[t[:, 0]]) < 0; t[m] = t[m][:, ::-1]
nb = h.neighbors; seen = np.zeros(len(t), bool); st = [0]; o = []
while st:
    x = st.pop()
    if seen[x]: continue
    seen[x] = True; o.append(x); st += [y for y in rng.permutation(nb[x]) if not seen[y]]
t = t[o]; k = rng.integers(0, 3, len(t)); t = np.stack([t[np.arange(len(t)), (k + j) % 3] for j in range(3)], 1); save("I", size(body(u)[t]))
