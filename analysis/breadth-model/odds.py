"""E11, E12, E4b.   nice PYTHON -B analysis/breadth-model/odds.py WORK > analysis/breadth-model/odds.txt"""
import numpy as np, sys; sys.path.insert(0, "analysis/breadth-model"); from cube import *
S2 = 2 * .45 ** 2; F, r = load(); inner = ((r > 7) & (r < 30)).all(1); rng = np.random.default_rng(0)
U = [(i, k, (i - END[k]) / (OUT0[k] - END[k])) for k in range(1, 16) for i in range(END[k], OUT0[k]) if inner[i]]; S = [(i, (i - 10614) / (15030 - 10614)) for i in range(10614, 15030) if inner[i]][::3]
Rall = np.einsum("kba,jcb->kjac", RX[:16], RY).reshape(256, 3, 3); ua = {i: (np.einsum("jba,b->ja", RY, F[i, 0]), np.einsum("jba,b->ja", RY, F[i, 1])) for i, _, _ in U}; sa = {i: (Rall @ F[i, 0], Rall @ F[i, 1]) for i, _ in S}
def lo(a, b, A, B):
    ra, rb = np.linalg.norm(a[0]), np.linalg.norm(b[0]); u, v = a / ra, b / rb; f = lambda P, Q: np.exp(-(ra * ra * (2 - 2 * u @ P.T) + rb * rb * (2 - 2 * v @ Q.T)) / S2).mean(); return np.log((f(A, B) + f(B, A)) / 2 + 1e-9)
def L8(v, sub=1):
    n = len(v); w = max(1, int(WIN * n)); X = np.einsum("kab,nb->kna", RX, v); return np.array([lo(*ua[i], X[k][q], X[k + 1][q]) for i, k, p in U[::sub] for q in [slice(max(0, int(p * n) - w), int(p * n) + w + 1)]])
def L10(v, e, sub=1):
    n = len(e); w = max(1, int(WIN * n)); A, B = v[e[:, 0]], v[e[:, 1]]; return np.array([lo(*sa[i], A[q], B[q]) for i, p in S[::sub] for q in [slice(max(0, int(p * n) - w), int(p * n) + w + 1)]])
if __name__ == "__main__":
    ku = np.array([k for _, k, _ in U]) % 2 == 1; ks = np.arange(len(S)) % 2 == 1; v, e = shape("cube3"); V = v @ POS[20].T; a, b = L8(V), L10(V, e); print("cube x 3: corners %.3f, edges %.3f (mean log odds an edge)" % (a.mean(), b.mean())); g = lambda x, y, m: "%.2f / %.2f" % ((x - y)[m].mean(), (x - y)[~m].mean())
    print("gain of the cube x 3 an edge, odd half / even half\n  backwards: corners", g(a, L8(V[::-1]), ku), " edges", g(b, L10(V, e[::-1]), ks), flush=True)
    sh = [((a - L8(V[rng.permutation(len(V))])).mean(), (b - L10(V, e[rng.permutation(len(e))])).mean()) for _ in range(20)]; print("  shuffled, least of 20: corners %.2f, edges %.2f" % tuple(np.min(sh, 0)), flush=True)
    for k in ("cube2", "cube4", "cubeSimple3", "ico3", "ico4", "uv16x16", "uv32x16"):
        q, f = shape(k); P8 = max(POS, key=lambda M: L8(q @ M.T, 6).mean()); P10 = max(POS, key=lambda M: L10(q @ M.T, f, 6).mean()); print(f"  {k:12s} corners {g(a, L8(q @ P8.T), ku)}   edges {g(b, L10(q @ P10.T, f), ks)}", flush=True)
    def uniq(p): return np.unique(np.round(p, 4) + 0., axis=0, return_inverse=True)
    def screw(p, ed, R, merge):
        n = len(p); q = np.concatenate([p @ R[k].T for k in range(16)]); s = [ed + n * k for k in range(16)] + [np.c_[np.arange(n) + n * k, np.arange(n) + n * ((k + 1) % 16)] for k in range(16)]; ed = np.concatenate(s)
        if merge: q, i = uniq(q); ed = np.sort(i.ravel()[ed], 1); ed = np.unique(ed[ed[:, 0] != ed[:, 1]], axis=0)
        return q, ed
    raw_ = z["cube3|v"].astype(float) @ POS[20].T
    for nm, p in (("on a sphere", V), ("as Blender leaves it", raw_)):
        for m in ((0, 0), (1, 0), (0, 1), (1, 1)): q, f = screw(*screw(p, e, RX, m[0]), RY, m[1]); print(f"E4b {nm}, merged after X {m[0]}, after Y {m[1]}: corners {len(q)}, edges {len(f)}")
