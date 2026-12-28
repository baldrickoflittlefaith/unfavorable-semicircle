"""Lead's check of "SLIM's list is one closed surface of 4,710 squares". Uses squares.csv and corners.csv and the four WebM files; imports nothing.
A. SURFACE, from squares.csv alone: every side must be used equally often in each direction; one piece; every square a unit square of the grid.
B. EVERY CORNER BY ITSELF. Frame 2 + 14,130 r + 3 s + k shows corner k of square s. In each round the frames of one corner must be alike. For each corner used 3 times or more: the median distance between its uses over all rounds, against the same corner with the list moved by 501 + 300 m frames (m = 0 to 19, never a multiple of the round).
   Mark, fixed before running: at least 95% of these corners lie under the lowest 1% of the moved lists. A wrongly filled patch would fail in one place: the failing corners are listed by place in the list, in ten equal parts.
C. THE HIDDEN CORNER. One corner of each square is not sent. If the surface is right, it is sent by the neighbours, and nothing in the frames of the square itself should agree with it. Sending the hidden one in place of the second must raise the distance to that of a moved list for those frames. Mark: over 25 levels.
D. ORDER. Faces of neighbouring places, listed by Remesh, come from one box after another. Share of successive squares whose middles lie within 3 boxes, against 200 random orders. Described, no mark."""
import glob, subprocess, collections, numpy as np
P = "analysis/slim-mesh/"; q = np.loadtxt(P + "squares.csv", delimiter=",", skiprows=1, dtype=int); c = np.loadtxt(P + "corners.csv", delimiter=",", skiprows=1, dtype=int)[:, 1:]; a, b, h, d = q[:, 1:].T; n = len(q)
ring = np.stack([a, b, h, d], 1) if (np.abs(c[a] - c[h]).sum(1) != 1).mean() > .5 else np.stack([a, b, d, h], 1)
for t in (np.stack([a, b, h, d], 1), np.stack([a, b, d, h], 1), np.stack([b, a, h, d], 1)):
    s = np.abs(c[t] - c[np.roll(t, -1, 1)]).sum(2)
    if (s == 1).mean() > .99: ring = t
unit = (np.abs(c[ring] - c[np.roll(ring, -1, 1)]).sum(2) == 1).all(1).mean(); E = collections.Counter(zip(ring.ravel(), np.roll(ring, -1, 1).ravel())); bad = sum(v != E.get((y, x), 0) for (x, y), v in E.items())
par = list(range(len(c)))
def f(x):
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
for r in ring:
    for x in r[1:]: par[f(x)] = f(r[0])
print("A.", n, "squares,", len(c), "corners; share that are unit squares", unit, "; sides not matched in the other direction:", bad, "of", len(E), "; pieces:", len({f(x) for x in range(len(c))}))
V = np.concatenate([np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", glob.glob(f"archive-org/unfavorablesemicircle_201912/youtube2/*SLIM {i}-*.webm")[0], "-fps_mode", "passthrough", "-vf", "crop=20:20,scale=1:1:flags=area,format=rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, 3)[:21600] for i in range(4)]).astype(float)
R = 3 * n
def spread(L, shift):
    o = np.argsort(L, kind="stable"); u, i0, m = np.unique(L[o], return_index=True, return_counts=True); out = {}
    for x, i, k in zip(u, i0, m):
        if k < 3: continue
        p = o[i:i + k]; A, B = np.triu_indices(k, 1); z = []
        for r in range(6):
            s = 2 + shift + r * R; w = p + s
            if w.max() < len(V): z.append(np.linalg.norm(V[w[A]] - V[w[B]], axis=1))
        out[int(x)] = float(np.median(np.concatenate(z)))
    return out
L = np.stack([a, b, d], 1).ravel(); T = spread(L, 0); N = np.concatenate([list(spread(L, 501 + 300 * m).values()) for m in range(20)]); lim = np.percentile(N, 1); v = np.array(list(T.values()))
print(f"B. corners used 3 times or more: {len(v)}; median distance {np.median(v):.1f} levels, moved lists {np.median(N):.1f}, their lowest 1% {lim:.1f}; corners under it: {(v < lim).mean():.3f}")
first = {}
for i, x in enumerate(L): first.setdefault(int(x), i)
z = np.array([[first[x] * 10 // len(L), y >= lim] for x, y in T.items()]); print("   share failing in ten parts of the list:", [round(float(z[z[:, 0] == k, 1].mean()), 3) for k in range(10)])
def cross(col):
    U = collections.defaultdict(list)
    for i, x in enumerate(L): U[int(x)].append(i)
    z = []
    for s in range(n):
        for i in U[int(col[s])]:
            if i // 3 != s:
                for r in range(5): z.append(np.linalg.norm(V[2 + r * R + 3 * s + 1] - V[2 + r * R + i]))
    return np.median(z)
print(f"C. frame of the second corner against the other uses of: the second corner {cross(b):.1f}; the corner not sent {cross(h):.1f}")
M = c[ring].mean(1); near = lambda M: (np.abs(np.diff(M, axis=0)).max(1) <= 3).mean(); g = np.random.default_rng(1); print(f"D. successive squares within 3 boxes: {near(M):.3f}; random orders: highest {max(near(M[g.permutation(n)]) for _ in range(200)):.3f}")
