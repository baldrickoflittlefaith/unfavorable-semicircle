"""Checks 3a to 3e: volume, closed or not, halves, row length."""
import numpy as np; from scipy import ndimage; from common import *; from corners import test
rng = np.random.default_rng(3); c = np.load(f"{W}/colours.npy"); P = rgb(c).reshape(-1, 3, 3)
def sums(P, name):
    P = P - P.reshape(-1, 3).mean(0); v = np.einsum("ij,ij->i", P[:, 0], np.cross(P[:, 1], P[:, 2])) / 6; A = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]) / 2; s = rng.choice([-1, 1], (1000, len(P)))
    V, sv = v.sum(), (s @ v).std(); r = L(A.sum(0)); q = L(s @ A); print(f"  {name:26s} volume {V:11.0f} = {V / sv:6.1f} spreads | area vectors {r:8.1f} = {100 * r / L(A).sum():5.2f}% of the area {L(A).sum():9.0f}; turned at random {np.percentile(q, 5):.0f} to {np.percentile(q, 95):.0f}", flush=True); return V
print("3a, 3b"); V = sums(P, "DIAGONAL"); [sums(X, n) for n, X in (("NO 1 from frame 1", rgb(c[1:-2]).reshape(-1, 3, 3)), ("NO 2 from frame 2", rgb(c[2:-1]).reshape(-1, 3, 3)), ("NO 3 swapped, colour alike", rgb(swapped(c.reshape(-1, 3, 3), rng))))]
q = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(float); q = q[:len(q) // 6 * 6].reshape(-1, 6, 3); sums(q[:, :3], "YES, CULLET, first threes"); sums(q.reshape(-1, 3, 3), "CULLET, all threes")
print("3c. body without the order, voxels")
from scipy.spatial import ConvexHull
X = P.reshape(-1, 3); print("  convex hull", round(ConvexHull(X).volume))
for s in (3, 4, 5, 6):
    g = np.zeros((X // s).astype(int).max(0) + 5, bool); g[tuple((X // s).astype(int).T + 2)] = True; f = ndimage.binary_fill_holes(ndimage.binary_closing(np.pad(g, 3), iterations=2)); w = ndimage.binary_closing(np.pad(g, 3), iterations=2); print(f"  voxel {s}: filled {f.sum() * s ** 3}, walls alone {w.sum() * s ** 3}, inside plus half the walls {(f.sum() - w.sum() / 2) * s ** 3:.0f} | list's volume / that = {abs(V) / ((f.sum() - w.sum() / 2) * s ** 3):.2f}")
print("3d"); m = len(P) // 2
for nm, Y in (("first half", P[:m]), ("second half", P[m:])): print(" ", nm, "opposite, same-way:", test(Y, 1.5)[1:3])
base = test(P, 1.5); r = [test(turned(P, rng), 1.5)[1] for _ in range(1000)]; print(f"  whole: {base[1]} opposite of {base[1] + base[2]}; 1,000 random turnings: middle {np.median(r):.0f}, highest {max(r)}")
print("3e"); t = test(P, 1.5, 2000)[3]; z = (t[:, 0] - t[:, 1]) / np.sqrt(np.maximum(t.sum(1), 1)); print("  k that stand out:", [(i + 1, t[i].tolist(), round(z[i], 1)) for i in range(2000) if z[i] >= 5 and t[i].sum() >= 10], "| highest five:", [(int(i) + 1, t[i].tolist(), round(z[i], 1)) for i in np.argsort(-z)[:5]], "| all k over 16:", t[16:].sum(0).tolist())
s = np.stack([L(P[:, i] - P[:, (i + 1) % 3]) for i in range(3)], 1); print("threes with two corners within 0.5 level: %.3f; all three: %.3f" % ((s.min(1) < .5).mean(), (s.max(1) < .5).mean()))
