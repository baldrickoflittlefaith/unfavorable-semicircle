"""CULLET's faces joined into pieces by shared borders only. Marks and method: parts.txt.   nice python3 -B parts.py TEXT >> parts.txt     TEXT: cullet_C.txt of analysis/sound-files/cullet_read.py"""
import re, sys, numpy as np
from collections import Counter
C = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(int); N = len(C) // 6; V = C[:N * 6].copy()
for i, l in enumerate(open(sys.argv[1], "rb").read().split(b"\r\n")):
    if i < len(V) and re.fullmatch(rb"\d{1,3},\d{1,3},\d{1,3}", l):
        t = np.array([int(x) for x in l.split(b",")])
        if np.abs(t - V[i]).max() <= 4: V[i] = t
F = V.reshape(N, 6, 3)[:, [0, 1, 2, 4]]
class Union:
    def __init__(s, n): s.p = np.arange(n)
    def top(s, a):
        while s.p[a] != a: s.p[a] = s.p[s.p[a]]; a = s.p[a]
        return a
    def join(s, a, b): s.p[s.top(a)] = s.top(b)
    def all(s): return np.array([s.top(i) for i in range(len(s.p))])
def corners(f, r, c, F):
    """The (r + 1) x (c + 1) corners of a block of r rows of c faces from face f on, and the largest gap inside it"""
    g = np.full((r + 1, c + 1, 3), np.nan); gap = 0
    for i in range(r * c):
        y, x = divmod(i, c)
        for (dy, dx), p in zip(((0, 0), (1, 0), (1, 1), (0, 1)), F[f + i]):
            if np.isnan(g[y + dy, x + dx, 0]): g[y + dy, x + dx] = p
            else: gap = max(gap, np.abs(g[y + dy, x + dx] - p).max())
    return g, gap
def units(F):
    out = []
    for f in range(0, N, 16):
        g, gap = corners(f, 4, 4, F)
        if gap <= 4: out.append((f, 16, g)); continue
        for h in (f, f + 8): out.append((h, 8, min((corners(h, 4, 2, F), corners(h, 2, 4, F)), key=lambda x: x[1])[0]))
    return out
k = -1      # the first program's pieces, face by face, put back in the order sent
names = []; G = []; X = []; Q = []
for l in open("analysis/cullet-shape/cullet.obj"):
    if l[0] == "v": X.append([float(x) for x in l.split()[1:4]])
    elif l[0] == "g": k += 1
    elif l[0] == "f": G.append(k); Q.append([int(x) - 1 for x in l.split()[1:5]])
X, Q, G = np.array(X), np.array(Q), np.array(G); que = [list(np.flatnonzero(G == g)) for g in range(k + 1)]; head = [0] * (k + 1); ref = np.zeros(N, int); v4 = C[:N * 6].reshape(N, 6, 3)[:, [0, 1, 2, 4]]
for i in range(N): d = [np.abs(X[Q[q[h]]] - v4[i]).max() if h < len(q) else 1e9 for q, h in zip(que, head)]; g = int(np.argmin(d)); ref[i] = g; head[g] += 1
def report(U, tag):
    from scipy.spatial import cKDTree
    B = {3: [], 5: []}
    for i, (_, _, g) in enumerate(U):
        for e in (g[:, 0], g[-1], g[::-1, -1], g[0, ::-1]): B[len(e)].append((i, e))       # one way round the block
    for T in (1, 1.5, 2, 3, 4):
        u = Union(len(U))
        for L in B.values():
            if not L: continue
            own = np.array([i for i, _ in L]); E = np.array([e.ravel() for _, e in L]); R = np.array([e[::-1].ravel() for _, e in L])
            near = [[(np.abs(E[i] - R[j]).sum(), abs(int(own[i]) - int(own[j])), j) for j in q if own[j] != own[i]] for i, q in enumerate(cKDTree(E).query_ball_tree(cKDTree(R), T + .01, p=np.inf))]
            best = [min(q)[2] if q else -1 for q in near]
            for i, j in enumerate(best):
                if j >= 0 and best[j] == i: u.join(own[i], own[j])
        W = u.all(); r = np.array([ref[f] for f, _, _ in U]); pairs = set(zip(W, r)); n = len(set(W))
        cut, run = (sum(c > 1 for c in Counter(p[k] for p in pairs).values()) for k in (1, 0))
        print("%s, T %.1f: %d pieces; the same blocks together as in the first program: %s; its pieces cut up: %d; pieces that mix several of its: %d" % (tag, T, n, n == len(set(ref)) == len(pairs), cut, run), flush=True)
U = units(F); print("%d blocks of 16 and %d halves of 8; blocks whose faces the first program puts in two pieces: %d" % (sum(n == 16 for _, n, _ in U), sum(n == 8 for _, n, _ in U), sum(len(set(ref[f:f + n])) > 1 for f, n, _ in U)))
report(U, "CULLET"); rng = np.random.default_rng(0); report([(f, n, g + rng.uniform(-10, 10, 3)) for f, n, g in U], "control, blocks moved")
