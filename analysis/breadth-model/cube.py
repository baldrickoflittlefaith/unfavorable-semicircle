"""E8, E10: do the inner edges follow the corner list and the edge list of a cube subdivided three times?   nice PYTHON -B analysis/breadth-model/cube.py WORK > analysis/breadth-model/cube.txt   (WORK: E.npy from noise.py, bl/shapes.npz from shapes.py)"""
import numpy as np, sys, itertools; W = sys.argv[1]; T = np.pi / 8; LIM = 1.2; WIN = .07
SX = [0, .13, .5, .91, 1.34, 1.87, 2.72, 3.8, 4.66, 5.85, 9.65, 15.42, 26.56, 200]; LX = [0, .09, .27, .36, .41, .64, .78, .75, .8, .73, .44, .35, .4, .4]   # shortening of an edge by the video, seen length -> lost, from the edges about Y in block 0 to 4,230
SZ = [0, .33, .68, .87, 1.38, 2.01, 3.09, 3.99, 5.09, 9.12, 14.9, 27, 200]; LZ = [0, .43, .61, .88, 1.14, 1.5, 1.45, 1.53, 1.49, .77, .69, .57, .57]
def load():
    E = np.load(W + "/E.npy"); m = E.mean(1); d = E[:, 1] - E[:, 0]; a = np.abs(d); d = d + np.sign(d) * np.stack([np.interp(a[:, 0], SX, LX), np.interp(a[:, 1], SX, LX), np.interp(a[:, 2], SZ, LZ)], 1); return np.stack([m - d / 2, m + d / 2], 1), np.linalg.norm(E, axis=-1)
def rot(ax, t):
    i, j = [(1, 2), (2, 0), (0, 1)][ax]; M = np.eye(3); M[i, i] = M[j, j] = np.cos(t); M[i, j] = -np.sin(t); M[j, i] = np.sin(t); return M
RX = np.array([rot(0, k * T) for k in range(17)]); RY = np.array([rot(1, k * T) for k in range(16)])
END = [4835, 4918, 5289, 5693, 6088, 6431, 6835, 7241, 7618, 7997, 8377, 8789, 9152, 9524, 9910, 10259, 10614]; OUT0 = [4835, 5199, 5609, 6007, 6358, 6746, 7155, 7529, 7921, 8308, 8711, 9088, 9442, 9837, 10199, 10536]
POS = [M for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3) for M in [np.eye(3)[list(p)] * np.array(s)[:, None]] if np.linalg.det(M) > 0]
z = np.load(W + "/bl/shapes.npz")
def shape(k): v = z[k + "|v"].astype(float); return v / np.linalg.norm(v, axis=1)[:, None], z[k + "|e"]
def misses(a, b, A, B):
    """a, b: the edge's ends with the steps taken off (steps x 3), A, B: predicted ends (candidates x 3), all scaled by the ends' radii -> smallest miss"""
    ra, rb = np.linalg.norm(a[0]), np.linalg.norm(b[0]); u, v = a / ra, b / rb
    f = lambda P, Q: ra * ra * (2 - 2 * u @ P.T) + rb * rb * (2 - 2 * v @ Q.T); return np.sqrt(max(min(f(A, B).min(), f(B, A).min()), 0))
if __name__ == "__main__":
    F, r = load(); inner = ((r > 7) & (r < 30)).all(1); rng = np.random.default_rng(0)
    U = [(i, k, (i - END[k]) / (OUT0[k] - END[k])) for k in range(1, 16) for i in range(END[k], OUT0[k]) if inner[i]]; S = [(i, (i - 10614) / (15030 - 10614)) for i in range(10614, 15030) if inner[i]][::3]
    print("edges scored: spun about X", len(U), "; cube's own", len(S), "(every third)", flush=True)
    Rall = np.einsum("kba,jcb->kjac", RX[:16], RY).reshape(256, 3, 3)    # Rx(k)^T Ry(j)^T
    ua = {i: (np.einsum("jba,b->ja", RY, F[i, 0]), np.einsum("jba,b->ja", RY, F[i, 1])) for i, _, _ in U}; sa = {i: (Rall @ F[i, 0], Rall @ F[i, 1]) for i, _ in S}
    def E8(v, sub=1):
        n = len(v); w = max(1, int(WIN * n)); X = np.einsum("kab,nb->kna", RX, v); h = []
        for i, k, p in U[::sub]: q = slice(max(0, int(p * n) - w), int(p * n) + w + 1); h.append(misses(*ua[i], X[k][q], X[k + 1][q]) < LIM)
        return np.mean(h)
    def E10(v, e, sub=1):
        n = len(e); w = max(1, int(WIN * n)); A, B = v[e[:, 0]], v[e[:, 1]]; h = []
        for i, p in S[::sub]: q = slice(max(0, int(p * n) - w), int(p * n) + w + 1); h.append(misses(*sa[i], A[q], B[q]) < LIM)
        return np.mean(h)
    def best(f, vs): c = [f(v, 6) for v in vs]; j = int(np.argmax(c)); return j, f(vs[j]), np.median(c)
    v, e = shape("cube3"); j, s8, md = best(E8, [v @ M.T for M in POS]); print(f"E8  cube x 3: {s8:.3f} in position {j} {POS[j].astype(int).tolist()} (middle of 24 positions {md:.3f})", flush=True); M = POS[j]
    j2, s10, md2 = best(lambda v, k=1: E10(v, e, k), [v @ M_.T for M_ in POS]); print(f"E10 cube x 3: {s10:.3f} in position {j2} (middle {md2:.3f}); in the position of E8 {E10(v @ M.T, e):.3f}", flush=True)
    V = v @ M.T; print(f"  read backwards: E8 {E8(V[::-1]):.3f}, E10 {E10(V, e[::-1]):.3f}", flush=True); a = [E8(V[rng.permutation(len(V))], 3) for _ in range(20)]; b = [E10(V, e[rng.permutation(len(e))], 3) for _ in range(20)]; print("  shuffled lists, 20: E8 middle %.3f, most %.3f; E10 middle %.3f, most %.3f" % (np.median(a), max(a), np.median(b), max(b)), flush=True)
    for k in ("cube2", "cube4", "cubeSimple3", "ico3", "ico4", "uv16x16", "uv32x16"):
        v, e = shape(k); q = best(E8, [v @ M_.T for M_ in POS]); t = best(lambda v, k=1: E10(v, e, k), [v @ M_.T for M_ in POS]); print(f"  rival {k:12s} corners {len(v):5d} edges {len(e):5d}: E8 {q[1]:.3f} (candidates a window {int(2 * WIN * len(v))}), E10 {t[1]:.3f} ({int(2 * WIN * len(e))})", flush=True)
