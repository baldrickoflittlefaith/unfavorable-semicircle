"""Counts the corners that fail the test of lead_check.py (part B), which printed only a rounded share, and prints the extent of the grid, the number of sent corners and the colours of the worked example.  nice PYTHON -B analysis/slim-page/corner_count.py   (project folder)"""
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
print("FAILING", int((v >= lim).sum()), "of", len(v))
print("grid extent", c.max(0)-c.min(0)+1, "sent corners", len(set(L.tolist())), "uses hist", collections.Counter(collections.Counter(L.tolist()).values()))
G=lambda r,i:V[2+r*R+i-2] 
for r,i in ((0,1372),(0,1374),(0,1385),(1,1372),(1,1374),(1,1385)): print(r,i,V[r*R+i])
