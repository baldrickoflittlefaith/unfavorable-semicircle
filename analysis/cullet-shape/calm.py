"""The smoothed object that is drawn. In the five parts with small coarse faces the noise reaches across whole coarse faces, and least squares alone turns it into folds.
There the coarse mesh is also asked to be even (each coarse corner near the middle of its neighbours), as strongly as gives the least error on made parts with known noise.
nice python -B analysis/cullet-shape/calm.py WORKDIR   (after smooth.py)"""
import sys; sys.path.insert(0, "analysis/cullet-shape"); from smooth import *; from collections import defaultdict; from scipy.ndimage import gaussian_filter, map_coordinates
M = pickle.load(open(W + "/cage.pkl", "rb")); D = pickle.load(open(W + "/smooth.pkl", "rb")); X, F, own, A, C, al, faces, pp = M["X"], M["F"], D["own"], D["A"].tocsr(), D["C"], D["al"], D["faces"], M["polypart"]; rng = np.random.default_rng(6); n = len(C)
nb = defaultdict(set); [(nb[a].add(b), nb[b].add(a)) for f in faces for a, b in zip(f, f[1:] + f[:1])]; ei = np.zeros(len(X), int)
R, K, V = [], [], []; [(R.extend([i] * (len(nb[i]) + 1)), K.extend([i, *nb[i]]), V.extend([1.] + [-1 / len(nb[i])] * len(nb[i]))) for i in range(n)]; U = csr_matrix((V, (R, K)), (n, n)); part_of = np.zeros(n, int); [part_of.__setitem__(f, pp[i]) for i, f in enumerate(faces)]
def solve2(X, lam): L = U.multiply(np.sqrt(lam[part_of])[:, None]).tocsr(); return splu((A.T @ A + L.T @ L + 1e-6 * identity(n)).tocsc()).solve(A.T @ X + 1e-6 * C)
def field(P, reach=.9): lo = P.min(0) - 3; g = gaussian_filter(rng.normal(size=np.ceil(np.ptp(P, 0) / .6).astype(int) + 12), reach / .6); return map_coordinates(g / g.std(), ((P - lo) / .6).T, order=1)
fine = [4, 5, 28, 33, 34]; np_ = own.max() + 1; tries = [0, 1, 3, 10, 30, 100, 300]; base = np.zeros(np_); base[fine] = 30; keep = None
for turn in range(3):                       # the made object is the smooth one of the turn before
    P0 = A @ solve2(X, base); n0 = normals(P0, F); d = np.zeros(len(X)); amp = {p: np.sqrt(((X - P0)[own == p] ** 2).sum(1).mean() - .25) for p in fine}
    for p in fine: d[own == p] = field(P0[own == p]) * amp[p]
    made = (P0 + d[:, None] * n0).round(); err = {}
    for l in tries: lam = np.zeros(np_); lam[fine] = l; Q = A @ solve2(made, lam); err[l] = [np.sqrt(((Q - P0)[own == p] ** 2).sum(1).mean()) for p in fine]
    best = [min(tries, key=lambda l: err[l][i]) for i in range(5)]; print("turn", turn + 1, "noise put in", {p: round(float(a), 2) for p, a in amp.items()}); [print("   evenness %4d: distance from the made surface, parts %s: %s" % (l, fine, np.round(e, 2).tolist())) for l, e in err.items()]; print("   best", best); base[fine] = best
P = A @ solve2(X, base); r = X - P; print("drawn: left over per coordinate, rms %.3f (least squares alone %.3f)" % (np.sqrt((r ** 2).mean()), np.sqrt((D["r"] ** 2).mean()))); print("size of each part, smoothed: ", {p: np.ptp(P[own == p], 0).round().astype(int).tolist() for p in fine})
pickle.dump(dict(P=P, own=own, C=solve2(X, base)), open(W + "/calm.pkl", "wb"))
