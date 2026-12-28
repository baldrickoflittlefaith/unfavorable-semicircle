"""Part 1, added after describe.py: the six parts outside 20 boxes from the hub, each with its plane, thickness and share of its hull. python3 -B outer.py > outer.txt"""
from body import *
from scipy.spatial import ConvexHull
G = fond(); hub = np.array([34., 34, 35]); X = np.argwhere(G); H = G.copy(); H[tuple(X[np.linalg.norm(X - hub, axis=1) < 20].T)] = False; l, k = ND.label(H, ND.generate_binary_structure(3, 3)); N = []
for i in sorted(range(1, k + 1), key=lambda i: -(l == i).sum()):
    P = np.argwhere(l == i).astype(float)
    if len(P) < 20: continue
    q = P - P.mean(0); n = np.linalg.eigh(q.T @ q)[1][:, 0]; N.append(n); d = q @ n; E = np.linalg.eigh(q.T @ q)[1][:, 1:]; c = np.unique(np.rint(q @ E / 2).astype(int), axis=0, return_inverse=True)[1]; m = np.bincount(c, d) / np.bincount(c); z = np.bincount(c)
    print(f"corners {len(P)}, plane normal {n.round(2)}, reach {np.linalg.norm(P - hub, axis=1).max():.1f}, middle sheet off its plane rms {m[z >= 3].std():.2f}, thickness middle {np.median(z[z >= 3]) / 4:.1f}, plane passes the hub at {abs((hub - P.mean(0)) @ n):.1f}, share of its hull {len(P) / ConvexHull(P).volume:.2f}")
print("angles between the planes\n", np.degrees(np.arccos(np.abs(np.array(N) @ np.array(N).T).clip(0, 1))).round(0))
