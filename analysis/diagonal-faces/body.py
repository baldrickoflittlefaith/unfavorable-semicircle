"""Closed curved bodies of irregular triangles, listed in a walk over neighbors.   PYTHON -B body.py WORK NAME SEED POINTS 0|1      POINTS: number of points; 1 = Blender may dissolve points"""
import sys, numpy as np; from scipy.spatial import ConvexHull, cKDTree
def walk(nb, rng):
    seen = np.zeros(len(nb), bool); st = [0]; o = []
    while st:
        x = st.pop()
        if seen[x]: continue
        seen[x] = True; o.append(x); st += [y for y in rng.permutation(nb[x]) if not seen[y]]
    return np.array(o)
if __name__ == "__main__":
    W, name, seed, n, pts = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:]); r = np.random.default_rng(seed); u = r.normal(size=(n, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
    for _ in range(3): i = cKDTree(u).query(u, 7)[1]; u = u - .25 * (u[i[:, 1:]].mean(1) - u); u /= np.linalg.norm(u, axis=1)[:, None]
    h = ConvexHull(u); t = h.simplices.copy(); m = np.einsum("ij,ij->i", np.cross(u[t[:, 1]] - u[t[:, 0]], u[t[:, 2]] - u[t[:, 0]]), u[t[:, 0]]) < 0; t[m] = t[m][:, ::-1]; t = t[walk(h.neighbors, r)]
    K = r.normal(0, 2., (40, 3)); ph = r.uniform(0, 6.28, 40); ax = [1.25, r.uniform(.6, .9), r.uniform(.4, .6)]; bend = r.uniform(.2, .5); lobe = r.uniform(.4, .7)
    p = u * ((1 + .06 * np.sin(u @ K.T * 1.7 + ph).sum(1) / 3) * (.55 + lobe * u[:, 0] ** 2))[:, None] * ax; p[:, 1] += bend * np.sin(2.2 * p[:, 0]); np.savez(f"{W}/{name}-body.npz", V=p, F=t, points=pts); print(name, "seed", seed, "points", len(p), "triangles", len(t))
