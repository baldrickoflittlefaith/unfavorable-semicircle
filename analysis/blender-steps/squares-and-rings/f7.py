"""F7 and F8 of CHECKS.txt: the rings as an open edge pulled out five times.  from the project folder: PYTHON -B f7.py > f7.txt"""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = ["analysis/stem-ball", "analysis/stem-blender", H]
import numpy as np; from numba import njit, prange; from joins import align; from data import corners, groups, R
rng = np.random.default_rng(7); c = corners(groups()); r3 = lambda a, n: align([c[k * R + a:k * R + a + n] for k in range(3)])
noise = lambda X: float(np.sqrt(X.mean(2).var(0, ddof=1).sum(1).mean() / len(X)))
Z = np.load(H + "/w/bases.npz"); BASE = {str(n): Z["b%d" % i] for i, n in enumerate(Z["names"])}
def around(E):
    """place of every edge round its loop, by walking along shared points; ends turned the same way round"""
    k = [[tuple(np.round(p, 5)) for p in e] for e in E]; n = len(E); at = {}
    for i, e in enumerate(k):
        for p in e: at.setdefault(p, []).append(i)
    pos = np.full(n, -1); E = E.copy(); i, p = 0, k[0][0]
    for j in range(n):
        pos[i] = j; a, b = k[i]
        if a != p: E[i] = E[i][::-1]; a, b = b, a
        p = b; i = [q for q in at[p] if q != i][0]
    assert sorted(pos) == list(range(n)); return pos, E
def orders(pos, n):
    o = {"edge list": [np.arange(n)], "round the ring": [np.argsort((z * pos + s) % n) for z in (1, -1) for s in range(n)]}
    for p in ((37, 67, 131, 257) if n == 32 else (257,)): o["address, mod %d" % p] = [q for q in {tuple(np.argsort((s + z * 5 * np.arange(n)) % p)) for s in range(p) for z in (1, -1)}]
    return {k: np.array(v) for k, v in o.items()}
B = {}
for n, E in BASE.items(): pos, E2 = around(E); B[n] = (E2, pos, orders(pos, len(E)))
def fit(M, E, O):
    """least residual over the orders O of a free linear map of the side middles onto M"""
    m = E.mean(1); u, s, _ = np.linalg.svd(m - m.mean(0), full_matrices=False); Q = u[:, s > 1e-6 * s[0]]; D = M - M.mean(0); e = (D ** 2).sum() - (np.einsum("oik,ia->oka", Q[O], D) ** 2).sum((1, 2)); i = e.argmin(); return e[i], i
def f7(M5, names):
    r = []
    for n in names:
        E, pos, O = B[n]
        for k, o in O.items(): v = [fit(M, E, o) for M in M5]; r.append((sum(x[0] for x in v), n, k, [int(x[1]) for x in v], [x[0] for x in v]))
    return sorted(r, key=lambda x: x[0])
def shared(C, n, k, idx):
    """corners with six loops shared: residual, best of 8 ways to number corners. C (5, 32, 4, 3)"""
    E, pos, O = B[n]; best = []
    Y = C.reshape(-1, 3)
    for z in (1, -1):
        for a in range(4):
            X = np.zeros((5, 32, 4, 24))
            for j in range(5):
                o = O[k][idx[j]]
                for q in range(4):
                    w = (a + z * q) % 4; end = E[o, 0 if w in (0, 3) else 1]; l = j + (w > 1); X[j, :, q, 4 * l:4 * l + 3] = end; X[j, :, q, 4 * l + 3] = 1
            X = X.reshape(-1, 24); best.append((((Y - X @ np.linalg.lstsq(X, Y, rcond=None)[0]) ** 2).sum(), a, z))
    return min(best)
@njit(parallel=True)
def agree(A, P):
    """A (rings, 32) places round the ring as seen; P (orders, 32) predicted places. best share within one place, over turn and mirror"""
    r = np.zeros(len(A)); n = A.shape[1]
    for i in prange(len(A)):
        b = 0
        for o in range(len(P)):
            for z in (1, -1):
                h = np.zeros(n, np.int64)
                for t in range(n): d = (A[i, t] - z * P[o, t]) % n; h[d] += 1
                for d in range(n): b = max(b, h[d] + h[d - 1] + h[(d + 1) % n])
        r[i] = b / n
    return r
def seen(M):
    D = M - M.mean(0); q = D @ np.linalg.svd(D, full_matrices=False)[2].T; return np.argsort(np.argsort(np.arctan2(q[:, 1], q[:, 0])))
if __name__ == "__main__":
    N32 = [n for n in B if n[:2] != "C4"]; print("bases", N32, "| orders for each ring:", sum(len(o) for n in N32 for o in B[n][2].values()))
    print("\nC4, positive control: rims of the discs, square subdivided 5 times")
    for d, a in dict(A=11225, B=13401, D=17023, E=19199, F=23551).items():
        X = r3(a + 2048, 128); M = X.mean((0, 2)); s = noise(X); sp = np.sqrt(((M - M.mean(0)) ** 2).sum(1).mean()); r = f7([M], ["C4 square, 5 times"]); print(f"   disc {d}: spread {sp:.2f} noise {s:.3f}", "; ".join(f"{x[2]}: miss {np.sqrt(x[0] / 128):.3f} = {np.sqrt(x[0] / 128) / s:.2f} x" for x in r))
    X = r3(29055, 160); C = X.mean(0).reshape(5, 32, 4, 3); M = C.mean(2); s = noise(X); sc = float(np.sqrt(X.var(0, ddof=1).sum(2).mean() / 3)); m = lambda e: np.sqrt(e / 160)
    print(f"\nRINGS: noise of a middle {s:.3f}, of a corner {sc:.3f}; spread of the middles inside each ring", [round(float(np.sqrt(((q - q.mean(0)) ** 2).sum(1).mean())), 2) for q in M])
    r = f7(M, N32)
    for e, n, k, i, v in r[:12]: x = shared(C, n, k, i); print(f"   {n} | {k} | miss {m(e):.3f} = {m(e) / s:.2f} x noise | by ring {[round(float(np.sqrt(q / 32) / s), 2) for q in v]} | corners, loops shared {np.sqrt(x[0] / 640):.3f} = {np.sqrt(x[0] / 640) / sc:.2f} x")
    neg = [f7([q[rng.permutation(32)] for q in M], N32)[0] for _ in range(200)]; nm = np.array([m(q[0]) for q in neg]) / s; print(f"   negative: 200 shufflings of the faces inside the rings: best {nm.min():.2f} x, middle {np.median(nm):.2f} x; accepted {(nm <= 1.5).sum()}")
    ex = 1 - r[0][0] / sum(((q - q.mean(0)) ** 2).sum() for q in M); print(f"   explained by the best, inside the rings: {ex:.1%}; best shuffled {max(1 - q[0] / sum(((w - w.mean(0)) ** 2).sum() for w in M) for q in neg):.1%}")
    A = np.array([seen(q) for q in M]); rnd = np.array([rng.permutation(32) for _ in range(5000)]); print("\nF8, order alone. Places round each ring as sent:"); [print("  ", a.tolist()) for a in A]
    res, cap = [], np.zeros(1000)
    for n in N32:
        for k, o in B[n][2].items(): P = B[n][1][o]; g = agree(A, P); h = agree(rnd, P).reshape(1000, 5).mean(1); cap = np.maximum(cap, h); res.append((g.mean(), n, k, g))
    for g, n, k, v in sorted(res, key=lambda x: -x[0])[:8]: print(f"   {n} | {k} | {g:.1%} | by ring {np.round(v, 2).tolist()}")
    print(f"   1,000 random sets, best of all bases and orders: highest {cap.max():.1%}, middle {np.median(cap):.1%}; limit 90%")
