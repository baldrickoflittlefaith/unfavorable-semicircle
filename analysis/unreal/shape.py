"""Does a point cloud (DUAL, LOCUS) match any 3D model, whatever its turn, mirror, scale and place?
usage: shape.py WORK OUT.tsv MODELS.pkl NPROC      (MODELS.pkl from models.py)       or: shape.py WORK control OUT.txt MODELS.pkl
Each shape: 6,000 points spread evenly over its surface (one per small cell), centred, scaled to mean-square radius 1.
Two tries per pair:  plain = turn, mirror, scale, shift;   stretch = any straight stretch or slant as well (both shapes first made round by whitening).
Search: 2,304 even turns x 2 mirrors scored with a 72-cell distance map, the best 8 (at least 15 degrees apart) refined by 30 rounds of nearest-point fitting.
Score = average distance to the other shape's nearest point, both ways, as a share of the shape's radius. 0 = same."""
import os
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, pickle, numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from multiprocessing import Pool
NR = 2304; g = np.arange(NR) + .5   # super-Fibonacci turns (Alexa 2022)
phi, psi = np.sqrt(2), 1.533751168755204288118041; a, b = 2 * np.pi * g / phi, 2 * np.pi * g / psi; r, R_ = np.sqrt(g / NR), np.sqrt(1 - g / NR)
ROT = Rotation.from_quat(np.c_[r * np.sin(a), r * np.cos(a), R_ * np.sin(b), R_ * np.cos(b)]).as_matrix(); ROT = np.concatenate([ROT, ROT @ np.diag([-1, 1, 1.])])
G, SP = 72, 2.6


def even(P, n=6000, seed=0):
    """n points, evenly spread: finest cell size that leaves at least n occupied cells"""
    P = np.asarray(P, float); P = P[np.random.default_rng(seed).permutation(len(P))]; s = max(np.ptp(P, 0).max(), 1e-9); lo = P.min(0); best = P
    for k in (24, 32, 45, 64, 90, 128, 180):
        c = np.floor((P - lo) / s * k).astype(int) @ [1, 1000, 1000000]; _, i = np.unique(c, return_index=True)
        if len(i) >= n: best = P[i]; break
    rng = np.random.default_rng(seed); return best[rng.permutation(len(best))[:n]]


def norm(P, stretch):
    P = P - P.mean(0)
    if stretch:
        w, V = np.linalg.eigh(np.cov(P.T))
        if w[0] < 1e-4 * w[2]: return None      # flat: cannot be made round
        P = P @ V / np.sqrt(w * 3)
    return P / np.sqrt((P ** 2).sum(1).mean())


class Target:
    def __init__(s, P):
        s.m = []
        for st in (0, 1):
            Q = norm(P, st); T = cKDTree(Q); x = (np.arange(G) + .5) / G * 2 * SP - SP; g = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)
            s.m.append((Q, T, T.query(g)[0].astype("f4")))

    def match(s, P, top=8, it=30):
        out = []
        for st, (Q, T, D) in enumerate(s.m):
            X = norm(P, st)
            if X is None: out.append((9., 9., np.eye(4))); continue
            q = X[:300] @ np.swapaxes(ROT, 1, 2); i = ((q + SP) / (2 * SP) * G).astype(int).clip(0, G - 1); d = D[i[..., 0] * G * G + i[..., 1] * G + i[..., 2]].mean(1); pick = []
            for j in np.argsort(d):
                if all((j < NR) != (k < NR) or np.trace(ROT[j].T @ ROT[k]) < 2.93 for k in pick): pick.append(j)
                if len(pick) == top: break
            res = []
            for j in pick:
                M = ROT[j].copy(); t = np.zeros(3); Y = X[:1200]; B = Q[:1200]
                for k in range(it):
                    Z = Y @ M.T + t; i1 = T.query(Z)[1]; KT = cKDTree(Z); i2 = KT.query(B)[1]
                    S = np.concatenate([Y, Y[i2]]); E = np.concatenate([Q[i1], B]); ms, me = S.mean(0), E.mean(0); H = (E - me).T @ (S - ms)
                    if st: N = H @ np.linalg.pinv((S - ms).T @ (S - ms))
                    else:
                        U, w, Vt = np.linalg.svd(H); f = np.sign(np.linalg.det(M)) * np.sign(np.linalg.det(U @ Vt)); F = np.diag([1, 1, f]); N = U @ F @ Vt * (w * np.diag(F)).sum() / ((S - ms) ** 2).sum()
                        if np.cbrt(abs(np.linalg.det(N))) < .7: N *= .7 / np.cbrt(abs(np.linalg.det(N)))      # never shrink to a blob
                    n = me - N @ ms; done = abs(N - M).max() < 1e-4; M, t = N, n
                    if done: break
                res.append((M, t))
            best = None
            for M, t in res:
                Z = X @ M.T + t; u = T.query(Z)[0]; v = cKDTree(Z).query(Q)[0]; sc = (u.mean() + v.mean()) / 2
                if best is None or sc < best[0]: A = np.eye(4); A[:3, :3] = M; A[:3, 3] = t; best = (sc, (np.sort(u)[:int(.7 * len(u))].mean() + np.sort(v)[:int(.7 * len(v))].mean()) / 2, A)
            out.append(best)
        return out


def degrade(P, seed, noise, keep, stretch=0):
    """turn, mirror, rescale, add noise (in 256ths of the range), round to whole levels, keep a share of the points and cut a corner off"""
    r = np.random.default_rng(seed); X = (P - P.mean(0)) / np.ptp(P, 0).max(); X = X @ np.diag(1 + stretch * r.uniform(-1, 1, 3)) @ Rotation.random(random_state=seed).as_matrix() @ np.diag([r.choice([-1, 1]), 1, 1])
    X = X / np.ptp(X, 0).max() * 220; X = np.round(X + r.normal(0, noise, X.shape)); n = r.normal(size=3); q = X @ n; return X[q <= np.quantile(q, keep)]


def init(W):
    global TG; TG = {n: Target(even(np.load(f"{W}/{n}.npy"))) for n in ("dual", "locus1", "locus")}


def one(m):
    o = []
    for n, T in TG.items():
        for st, (s, tr, A) in enumerate(T.match(m[1])): o.append((n, "stretch" if st else "plain", s, tr, m[0], A))
    return o


if __name__ == "__main__":
    W = sys.argv[1]
    if sys.argv[2] == "control":
        O = open(sys.argv[3], "w"); D = np.load(f"{W}/dual.npy").astype(float); L = np.load(f"{W}/locus1.npy").astype(float); M = pickle.load(open(sys.argv[4], "rb")); r = np.random.default_rng(5)
        def say(*a): print(*a, flush=True); print(*a, file=O, flush=True)
        say("Damaged copies against the original: plain score, stretch score (best 70% of points in brackets)")
        for nm, X in (("dual", D), ("locus1", L)):
            T = Target(even(X))
            for noise, keep, st in ((0, 1, 0), (1.5, 1, 0), (3, 1, 0), (6, 1, 0), (1.5, .9, 0), (1.5, .75, 0), (1.5, 1, .15), (1.5, 1, .35)):
                v = [T.match(even(degrade(X, s, noise, keep, st))) for s in range(4)]
                say(f"{nm} noise {noise} levels, {keep:.0%} kept, stretched up to {st:.0%}: plain", *["%.3f (%.3f)" % x[0][:2] for x in v], "| stretch", *["%.3f (%.3f)" % x[1][:2] for x in v])
        say("Other models made to look like DUAL (1.5 levels of noise, turned, mirrored), then looked for among 60 models: rank and score of the right one, best wrong one")
        big = [m for m in M if len(m[1]) >= 5000]; ok = [0, 0]; N = 20
        for k in r.permutation(len(big))[:N]:
            T = Target(even(degrade(big[k][1], int(k), 1.5, 1))); C = [big[k]] + [big[j] for j in r.permutation(len(big))[:60] if j != k]; v = np.array([[y[0] for y in T.match(c[1])] for c in C])
            for st in (0, 1): ok[st] += v[0, st] <= v[:, st].min()
            say(big[k][0][:60], *["%s right %.3f rank %d, best wrong %.3f;" % (("plain", "stretch")[st], v[0, st], (v[:, st] < v[0, st]).sum() + 1, v[1:, st].min()) for st in (0, 1)])
        say("right one first:", ok, "of", N)
    else:
        M = pickle.load(open(sys.argv[3], "rb")); np_ = int(sys.argv[4]); A = {}
        with Pool(np_, init, (W,)) as p, open(sys.argv[2], "w") as O:
            O.write("shape\ttry\tscore\tbest70\tmodel\n"); R = []
            for i, o in enumerate(p.imap_unordered(one, M, 4)): R += o
            R.sort(key=lambda x: x[:3]); O.writelines("%s\t%s\t%.4f\t%.4f\t%s\n" % x[:5] for x in R); pickle.dump([x for n in ("dual", "locus1", "locus") for t in ("plain", "stretch") for x in [y for y in R if y[0] == n and y[1] == t][:30]], open(W + "/best.pkl", "wb"))
        print(len(M), "models"); [print(*("%s %s %.3f (%.3f) %s" % x[:5] for x in [y for y in R if y[0] == n and y[1] == t][:6]), sep="\n") for n in ("dual", "locus1", "locus") for t in ("plain", "stretch")]
