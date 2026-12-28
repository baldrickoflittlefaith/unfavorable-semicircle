"""Shared: FOND's body as grid corners, the loss for made cases, bodies with arms made here. Used by the other scripts. Set SLIM_CACHE to an empty scratch folder and NUMBA_NUM_THREADS=1; run from the project folder."""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import sys, pickle, numpy as np
sys.path.insert(0, "analysis/slim-model"); from lib import *
SIDE, L = 54.5, 64
def quads(path):
    V, F = [], []
    for l in open(path):
        w = l.split()
        if w[:1] == ["v"]: V.append([float(x) for x in w[1:4]])
        if w[:1] == ["f"]: F.append([int(x) - 1 for x in w[1:]])
    return np.array(V), np.array(F)
def fond():
    "grid corners inside the closed surface, 65 x 65 x 65"
    V, F = quads("analysis/fond-closed/fond-closed.obj"); T = V[np.concatenate([F[:, [0, 1, 2]], F[:, [0, 2, 3]]])]; return cross(T, 65)[0]
NB = ND.generate_binary_structure(3, 1)
def spoil(G, rng, share=.04):
    "sets this share of the grid corners next to the surface wrong, keeps the largest piece"
    e = np.argwhere((ND.binary_dilation(G, NB) & ~G) | (G & ~ND.binary_erosion(G, NB))); k = e[rng.choice(len(e), int(share * len(e)), replace=False)]; G = G.copy(); G[tuple(k.T)] ^= True; return largest(G)
def lossy(inside2, rng):
    "from a grid twice as fine (129) to 65: detail under a box smoothed, then wrong corners"
    B = ND.gaussian_filter(inside2.astype(np.float32), 1.)[::2, ::2, ::2] > .5
    return spoil(largest(B), rng) if B.any() else B
def turn_any(rng):
    A = Rotation.random(random_state=int(rng.integers(1 << 31))).as_matrix(); return A * [-1, 1, 1] if rng.random() < .5 else A
def from_mesh(V, F, rng, stretch=None):
    "the solid is made in the object's own axes, so that an open surface is closed in the same way at every turn (Remesh closes open surfaces), and then turned"
    u = np.unique(F); lo, hi = V[u].min(0), V[u].max(0); n = 160; G = largest(cross(((V - (lo + hi) / 2) / (hi - lo).max() * n + (n + 4) / 2)[F], n + 5)[0]); M = turn_any(rng)
    if stretch is not None: M = M @ np.diag(stretch) @ turn_any(rng)
    X = np.argwhere(G ^ ND.binary_erosion(G, NB)).astype(float); q = X @ M.T; lo, hi = q.min(0), q.max(0); I = np.linalg.inv(M * (2 * SIDE / (hi - lo).max())); c = I @ ((lo + hi) / 2 * (2 * SIDE / (hi - lo).max()))
    return lossy(ND.affine_transform(G.astype(np.float32), I, offset=c - I @ (L + rng.uniform(-1, 1, 3)), output_shape=(2 * L + 1,) * 3, order=1) > .5, rng)
def from_field(f, rng, N=129):
    "f(places, size about 1) > 0 inside; brought to the longest side of 54.5 boxes"
    A = turn_any(rng); q = (np.stack(np.meshgrid(*[np.linspace(-1.6, 1.6, 81)] * 3, indexing="ij"), -1).reshape(-1, 3)); w = q[f(q @ A) > 0]; lo, hi = w.min(0), w.max(0); s = (hi - lo).max() / (2 * SIDE)
    g = (np.stack(np.meshgrid(*[np.arange(float(N))] * 3, indexing="ij"), -1).reshape(-1, 3) - (N - 1) / 2 - rng.uniform(-1, 1, 3)) * s + (lo + hi) / 2
    return lossy((np.concatenate([f(p @ A) for p in np.array_split(g, 20)]) > 0).reshape((N,) * 3), rng)
def arms(seed):
    "4 to 8 flat arms from one middle, each with its own direction, width, thickness and taper"
    r = np.random.default_rng([77, seed]); k = 4 + seed % 5; P = []
    for _ in range(k): P.append((Rotation.random(random_state=int(r.integers(1 << 31))).as_matrix(), r.uniform(.6, 1.), r.uniform(.12, .4), r.uniform(.04, .12), r.uniform(-.6, .8)))
    def f(X):
        v = .13 - np.linalg.norm(X, axis=1)
        for A, l, w, t, z in P: Y = X @ A; u = Y[:, 0] / l; v = np.maximum(v, np.minimum(np.minimum(Y[:, 0], l - Y[:, 0]), np.minimum(w * (1 + z * u) - np.abs(Y[:, 1]), t * (1 - .8 * u) - np.abs(Y[:, 2]))))
        return v
    return f
