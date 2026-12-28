"""Models for a smooth picture of 16 x 16 pixels, linear in their free numbers, and the error on pixels left out of the fit. Used by run.py."""
import numpy as np
N = 16; X = np.arange(N) + .5; RIDGE = 1e-4
FADE = {"cubic": lambda t: t * t * (3 - 2 * t), "quintic": lambda t: t ** 3 * (t * (6 * t - 15) + 10), "cosine": lambda t: (1 - np.cos(np.pi * t)) / 2, "line": lambda t: t}
def axis(s, o, kind):
    "16 x nodes: weights of the nodes at o + i*s, and weights times distance"
    u = (X - o) / s; i = np.floor(u + 1e-9).astype(int); f = u - i; lo = i.min(); n = i.max() - lo + 2; W = np.zeros((N, n)); D = np.zeros((N, n)); r = np.arange(N); i = i - lo
    if kind in FADE: w = FADE[kind](f); W[r, i] = 1 - w; W[r, i + 1] = w; D[r, i] = (1 - w) * f; D[r, i + 1] = w * (f - 1)
    else:
        if kind == "catmull": T = [(-f ** 3 + 2 * f ** 2 - f) / 2, (3 * f ** 3 - 5 * f ** 2 + 2) / 2, (-3 * f ** 3 + 4 * f ** 2 + f) / 2, (f ** 3 - f ** 2) / 2]
        else: T = [(1 - f) ** 3 / 6, (3 * f ** 3 - 6 * f ** 2 + 4) / 6, (-3 * f ** 3 + 3 * f ** 2 + 3 * f + 1) / 6, f ** 3 / 6]
        for k, t in enumerate(T): np.add.at(W, (r, np.clip(i + k - 1, 0, n - 1)), t)
    k = np.abs(W).max(0) > 1e-6; return W[:, k], D[:, k]
one = np.ones((N * N, 1))
def basis(name, s, oy, ox):
    f, w = name.split("-")
    if f == "cosines":
        c = np.cos(np.pi * X[:, None] * np.arange(N) / N); k = sorted((u * u + v * v, u, v) for u in range(N) for v in range(N))[:int(s)]; return np.stack([np.outer(c[:, u], c[:, v]).ravel() for _, u, v in k], 1)
    Wy, Dy = axis(s, oy, w); Wx, Dx = axis(s, ox, w)
    if f in ("value", "bilinear", "bicubic"): return np.kron(Wy, Wx)
    B = [np.kron(Wy, Dx), np.kron(Dy, Wx)]
    if f == "slice": B.append(np.kron(Wy, Wx))
    if f == "octaves": Wy, Dy = axis(s / 2, oy, w); Wx, Dx = axis(s / 2, ox, w); B += [np.kron(Wy, Dx) / 2, np.kron(Dy, Wx) / 2]
    return np.concatenate(([] if f == "slice" else [one]) + B, 1)
FAMILY = {"GRADIENT": ["grad-cubic", "grad-quintic", "octaves-cubic", "octaves-quintic", "slice-cubic", "slice-quintic"], "VALUE": ["value-cubic", "value-quintic", "value-cosine"], "BILINEAR": ["bilinear-line"], "BICUBIC": ["bicubic-catmull", "bicubic-bspline"], "COSINES": ["cosines-"]}
NAMES = [m for v in FAMILY.values() for m in v]
def parts(seed=0, block=1):
    m = N // block; p = np.random.default_rng(seed).permutation(m * m).reshape(8, -1); c = np.arange(N * N) // N // block * m + np.arange(N * N) % N // block; return [np.flatnonzero(np.isin(c, q)) for q in p]
def left_out(B, P):
    "matrix R: R @ y = error at each pixel when its part is left out (all pixels used)"
    A = B.T @ B; A.flat[::len(A) + 1] += RIDGE * np.trace(A) / len(A); H = B @ np.linalg.solve(A, B.T); R = np.eye(len(B)) - H; out = np.empty_like(R)
    for p in P: out[p] = np.linalg.solve(R[np.ix_(p, p)], R[p])
    return out
def spacings(name): return [2, 2.5, 8 / 3, 3, 3.5, 4, 4.5, 5, 16 / 3, 6, 6.5, 7, 7.5, 8, 10, 12, 16] if name.split("-")[0] in ("grad", "octaves", "slice") else [1.5, 1.75, 2, 2.25, 2.5, 8 / 3, 3, 3.5, 4, 4.5, 5, 16 / 3, 6, 7, 8, 10, 12, 16]
def settings(name, budget):
    if name == "cosines-": return [(k, 0, 0) for k in range(3, budget + 1)]
    return [(s, s * i / 6, s * j / 6) for s in spacings(name) for i in range(6) for j in range(6) if basis(name, s, s * i / 6, s * j / 6).shape[1] <= budget]
def fit(Y, budget=110, P=None, keep=None, names=NAMES, refine=45):
    """Y: pictures x 256. Lowest left-out error of each model for each picture: errors (pictures x models) and settings. keep: pixels used (others dropped)"""
    P = P or parts(); keep = np.arange(256) if keep is None else keep; back = {k: i for i, k in enumerate(keep)}; Q = [np.array([back[i] for i in p if i in back], int) for p in P]; Q = [q for q in Q if len(q)]; Z = Y[:, keep].T
    E = np.empty((len(Y), len(names))); S = np.empty((len(Y), len(names), 3))
    for j, m in enumerate(names):
        T = settings(m, budget); C = np.array([np.sqrt(np.mean((left_out(basis(m, *t)[keep], Q) @ Z) ** 2, 0)) for t in T])
        for n in range(len(Y)):
            o = np.argsort(C[:, n], kind="stable"); E[n, j] = C[o[0], n]; S[n, j] = T[o[0]]
            if m == "cosines-": continue
            for a in o[:2]:                                      # a short downhill walk in spacing and place
                t = np.array(T[a], float); e = C[a, n]; h = np.array([.12, .5, .5]) * [t[0] / 4, t[0] / 6, t[0] / 6]; k = 0
                while k < refine:
                    better = False
                    for d in range(3):
                        for g in (1, -1):
                            v = t.copy(); v[d] += g * h[d]; k += 1
                            if not 1.5 <= v[0] <= 16 or (m.split("-")[0] in ("grad", "octaves", "slice") and v[0] < 2): continue
                            B = basis(m, *v)
                            if B.shape[1] > budget: continue
                            q = np.sqrt(np.mean((left_out(B[keep], Q) @ Z[:, n]) ** 2))
                            if q < e: e, t, better = q, v, True; break
                    if not better: h /= 2
                    if h[0] < .004 * t[0]: break
                if e < E[n, j]: E[n, j], S[n, j] = e, t
    return E, S
def families(E, names=NAMES): return np.stack([E[:, [names.index(m) for m in v]].min(1) for v in FAMILY.values()], 1)
