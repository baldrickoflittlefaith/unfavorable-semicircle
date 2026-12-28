"""I2: flat pieces among the corners Remesh made: planes on which many neighbouring corners lie.   nice PYTHON -B analysis/point-source/planes.py WORK > analysis/point-source/planes.txt"""
import sys, resource, numpy as np; resource.setrlimit(resource.RLIMIT_AS, (2_800_000_000,) * 2); from scipy.spatial import cKDTree; S = sys.argv[1]
def planes(V, tol=.12, rad=4.5, least=12, it=60000, seed=0):
    r = np.random.default_rng(seed); t = cKDTree(V); left = np.ones(len(V), bool); out = []; nb = t.query_ball_point(V, rad)
    while True:
        best = (0,)
        idx = np.flatnonzero(left)
        for _ in range(it // 10):
            i = r.choice(idx); n = [j for j in nb[i] if left[j]]
            if len(n) < least: continue
            a, b = V[r.choice(n, 2, False)]; u = np.cross(a - V[i], b - V[i]); l = np.linalg.norm(u)
            if l < 1.5: continue
            u /= l; X = V[n]; k = np.abs((X - V[i]) @ u) < tol
            if k.sum() > best[0]: best = (k.sum(), np.array(n)[k], u)
        if best[0] < least: return out
        w = best[1]; m = V[w].mean(0); u = np.linalg.svd(V[w] - m)[2][2]; w = np.flatnonzero(left & (np.abs((V - m) @ u) < tol) & (np.linalg.norm(V - m, axis=1) < rad * 1.5)); out.append((len(w), m, u, np.sqrt(np.mean(((V[w] - m) @ u) ** 2)))); left[w] = False
if __name__ == "__main__":
    Z = np.load(S + "/un.npz"); V = Z["V"]; r = np.random.default_rng(1); d = V - np.stack(np.unravel_index(Z["u"], (33,) * 3), 1) - .5; print("corners off the middle of their box: spread", d.std(0).round(3), "outside the box", (np.abs(d) > .55).any(1).sum()); print("extent of the corners", V.min(0).round(2), V.max(0).round(2), "size", np.ptp(V, 0).round(2), "middle", ((V.max(0) + V.min(0)) / 2).round(2))
    P = planes(V); W = V + 0; W = np.stack(np.unravel_index(Z["u"], (33,) * 3), 1) + .5 + d[r.permutation(len(d))]; print("flat pieces: corners in each", [p[0] for p in P], "; the same boxes with the shifts exchanged at random:", [p[0] for p in planes(W)])
    for p in P[:40]: m = p[1] - 16; print(f"   {p[0]:3d} corners, middle {m.round(2)}, looks {(p[2] * np.sign(p[2] @ m)).round(2)}, distance of the plane from the cube's middle {abs(p[2] @ m):.2f}, spread {p[3]:.3f}")
