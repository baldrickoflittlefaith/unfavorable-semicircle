"""Tree order inside the plain 0-255 colour cube: try all 48 axis orders and directions, at several depths, plus the Hilbert
curve and Gray-code order as rivals. Score .5 = shuffled, 0 = perfect. Medians of 12 neighbours are used to calm video noise."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from treeorder import *


def hilbert(q, b):
    """3D Hilbert index (Skilling's method) of integer coordinates."""
    X = q.astype(np.int64).T.copy(); Q = 1 << b - 1
    while Q > 1:
        P = Q - 1
        for i in range(3):
            m = (X[i] & Q) > 0; t = (X[0] ^ X[i]) & P; X[0] = np.where(m, X[0] ^ P, X[0] ^ t); X[i] = np.where(m, X[i], X[i] ^ t)
        Q >>= 1
    X[1] ^= X[0]; X[2] ^= X[1]; t = np.zeros_like(X[0]); Q = 1 << b - 1
    while Q > 1: t = np.where(X[2] & Q, t ^ (Q - 1), t); Q >>= 1
    X ^= t; k = np.zeros_like(X[0])
    for j in range(b - 1, -1, -1):
        for i in range(3): k = k << 1 | (X[i] >> j & 1)
    return k


def rel(k):
    """Share of 400,000 random pairs, far or near, that stand in the wrong order (0 perfect, .5 shuffled)."""
    r = np.random.default_rng(1); i, j = np.sort(r.integers(0, len(k), (2, 400000)), 0); m = k[i] != k[j]; return (k[i][m] > k[j][m]).mean()


if __name__ == "__main__":
    sets = {"DUAL": held([f"{SERIES}/dual-{i}.rgb" for i in range(10)], 2), "FEND rest": np.load(TMP + "/fend.npy")[29404:], "STEM": load([ONE + "/stem.rgb"]), "LOCUS 0-7": load([f"{DATA}/locus-{i}.s2.rgb" for i in range(8)])}
    for n, P in sets.items():
        P = np.median(P[:len(P) // 12 * 12].reshape(-1, 12, 3), 1); R = []; H = []
        for fl in itertools.product((1, -1), repeat=3):
            Q = np.where(np.array(fl) > 0, P, 255.99 - P)
            for o in itertools.permutations(range(3)):
                nm = "".join(("+" if fl[c] > 0 else "-") + "RGB"[c] for c in o)
                R.append((*[round(float(rel(key(Q, np.zeros(3), np.full(3, 256.), o, l))), 4) for l in (1, 2, 3, 4, 6)], nm)); H.append((round(float(rel(hilbert((Q[:, o] / 16).astype(int), 4))), 4), nm))
        R.sort(key=lambda r: r[2]); print(n, "levels 1,2,3,4,6:", *R[:4], "...", R[-1], "| Hilbert best", min(H))
