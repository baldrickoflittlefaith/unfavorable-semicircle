"""Search one body among many solids: first choice by numbers that do not change with a turn, then overlap. Used by compare.py."""
from body import *
from scipy.special import sph_harm_y
K = 900; _i = np.arange(K) + .5; _th = np.arccos(1 - 2 * _i / K); _ph = np.pi * (1 + 5**.5) * _i; U = np.stack([np.sin(_th) * np.cos(_ph), np.sin(_th) * np.sin(_ph), np.cos(_th)], 1)
Y = np.stack([sph_harm_y(l, m, _th, _ph) for l in range(9) for m in range(-l, l + 1)]); DEG = np.array([l for l in range(9) for m in range(-l, l + 1)]); SH = (np.arange(12) + .5) / 12 * 2
def numbers(G, c, vol):
    r = SH * vol ** (1 / 3); p = np.rint(c + (r[:, None, None] * U).reshape(-1, 3)).astype(int); ok = ((p >= 0) & (p < G.shape[0])).all(1); v = np.zeros(len(p)); v[ok] = G[tuple(p[ok].T)]
    a = np.abs(v.reshape(12, K) @ Y.conj().T / K * 4 * np.pi) ** 2; return (np.sqrt(np.stack([a[:, DEG == l].sum(1) for l in range(9)], 1)) * SH[:, None]).ravel().astype(np.float32)
def even(G, size=RES):
    "the body brought to equal spread in all directions; longest side about 80 points"
    X = np.argwhere(G).astype(float); c = X.mean(0); w, E = np.linalg.eigh(np.cov(X.T)); W = E @ np.diag(w ** -.5) @ E.T; Z = (X - c) @ W; lo, hi = Z.min(0), Z.max(0); f = (size - 2) / (hi - lo).max(); N = size + 5; M = np.linalg.inv(W * f)
    return ND.affine_transform(G.astype(np.uint8), M, offset=c - M @ ((N - 1) / 2 + (c * 0) - f * (lo + hi) / 2), output_shape=(N,) * 3, order=0).astype(bool), size
def solid(G, n, name="", fill=""):
    return pack(name, fill, G.astype(np.uint8), n)
def centred(G):
    "the body cut out and put in the middle of its own grid (needed by the full count)"
    X = np.argwhere(G); lo, hi = X.min(0), X.max(0); n = int((hi - lo).max()) + 1; N = n + 5; Z = np.zeros((N,) * 3, np.uint8); Z[tuple((X - lo + (N - (hi - lo + 1)) // 2).T)] = 1; return Z, n
def remeshed(m):
    "a solid of the collection after Remesh's losses at FOND's size: detail under a box smoothed away, largest piece kept. None if that changes less than 3%"
    G = grid(m); B = ND.gaussian_filter(G.astype(np.float32), .5 * m["n"] / 54.5) > .5
    if B.sum() < 30: return None
    B = largest(B)
    if (B & (G > 0)).sum() > .97 * (B | (G > 0)).sum(): return None
    Z, n = centred(B); return solid(Z, n, m["name"], m["fill"] + ", remeshed") if n > 9 else None
class Body:
    def __init__(s, G, seed=0):
        s.X = np.argwhere(G).astype(float); s.c = s.X.mean(0); s.V = float(len(s.X)); s.num = numbers(G, s.c, s.V); o = np.random.default_rng(seed).permutation(len(s.X)); s.s1, s.s2 = s.X[o[:500]], s.X[o[:1500]]
    def quick(s, m, G=None):
        G = grid(m) if G is None else G; N, n, vol = m["N"], float(m["n"]), float(m["vol"]); S = n * (s.V / vol) ** (1 / 3) * np.ones(1); v = starts(s.s1, np.r_[s.c, s.V], G, N, n, vol, m["c"], FREE, S, D1); o = np.argsort(-v)[:24]
        A = FREE[o]; T = s.c - S[0] * (A @ m["c"]); v, A, S, T = climbs(s.s2, G, N, n, vol * len(s.s2) / s.V, A, np.repeat(S, 24), T, True); j = np.argsort(-v)[:3]; return float(v[j[0]]), A[j], S[j], T[j]
    def full(s, m, q, G=None):
        G = grid(m) if G is None else G; N, n = m["N"], float(m["n"]); v, A, S, T = climbs(s.X, G, N, n, float(m["vol"]), q[1], q[2], q[3], True); e = [exact(s.X, G, N, n, A[i], S[i], T[i]) for i in range(len(v))]; i = int(np.argmax(e)); return e[i], A[i], float(S[i]), T[i]
def search(b, S, NUM, first=700, load=None, last=12):
    "best models: list of (overlap, name, number of the solid), the best solid of each name; and the place of every solid in the first choice"
    d = np.linalg.norm(NUM - b.num, axis=1); o = np.argsort(d); load = load or (lambda m: m); q = {}
    for i in o[:first]:
        m = load(S[i])
        if m: q[i] = b.quick(m)
    best = {}
    for i in sorted(q, key=lambda i: -q[i][0]): best.setdefault(S[i]["name"], []).append(i)
    out = []
    for nm in list(best)[:last]:
        z = [(b.full(load(S[i]), q[i]), i) for i in best[nm][:2]]; z = max(z, key=lambda t: t[0][0]); out.append((z[0][0], nm, int(z[1]), z[0]))
    return sorted(out, key=lambda t: -t[0]), o
