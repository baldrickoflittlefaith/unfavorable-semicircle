"""F1 to F6 of CHECKS.txt.  from the project folder: NUMBA_NUM_THREADS=3 PYTHON -B score.py > score.txt   (needs w/lists-*.npz of gen.py)"""
import sys, os, glob, json, time; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = ["analysis/stem-ball", "analysis/stem-blender"]
import numpy as np; from numba import njit, prange
from joins import align; from data import corners, groups, R
rng = np.random.default_rng(20261226); c = corners(groups()); r3 = lambda a, n: align([c[k * R + a:k * R + a + n] for k in range(3)])
noise = lambda X: float(np.sqrt(X.mean(2).var(0, ddof=1).sum(1).mean() / len(X)))
def square_fit(q):
    """best exact square of four corners (one turn, one size, one middle)"""
    m = q.mean(0); u = (q[0] - q[2]) / 2; v = (q[1] - q[3]) / 2; U, s, Vt = np.linalg.svd(np.stack([u, v]), full_matrices=False); A = U @ Vt * s.mean(); return np.array([m + A[0], m + A[1], m - A[0], m - A[1]])
def targets():
    T = {}; X = r3(29055, 160); C = X.mean(0); T["RINGS"] = (C.mean(1), noise(X)); s = T["RINGS"][1]
    for n, a in (("C1 disc F", 23551), ("C2 half cube", 25727)): Y = r3(a, 160); T[n] = (Y.mean((0, 2)), noise(Y))
    for k in range(3): T["neg rings, corners shuffled %d" % k] = (rng.permutation(C.reshape(-1, 3)).reshape(-1, 4, 3).mean(1), s)
    for k in range(3): T["neg rings, faces shuffled %d" % k] = (rng.permutation(C.mean(1)), s)
    S = c[:7]; E = np.array([square_fit(q) for q in S]); sn = float(np.sqrt(((S - E) ** 2).sum() / 35 * 3)); Q = {"SQUARES": S}
    for k in range(3): Q["neg squares, corners shuffled %d" % k] = rng.permutation(S.reshape(-1, 3)).reshape(7, 4, 3)
    for k in range(3):
        G = []
        for q in S: u = np.linalg.qr(rng.normal(size=(3, 3)))[0]; G.append((q - q.mean(0)) @ u + q.mean(0))
        Q["neg squares, turned at random %d" % k] = np.array(G)
    return T, Q, sn, S
@njit(cache=False)
def nuc(S):
    """sum of the three singular values"""
    A = S.T @ S; q = (A[0, 0] + A[1, 1] + A[2, 2]) / 3; p1 = A[0, 1] ** 2 + A[0, 2] ** 2 + A[1, 2] ** 2; p2 = (A[0, 0] - q) ** 2 + (A[1, 1] - q) ** 2 + (A[2, 2] - q) ** 2 + 2 * p1
    if p2 <= 1e-24 * q * q or q <= 0: return 3 * np.sqrt(max(q, 0.))
    p = np.sqrt(p2 / 6); B = (A - q * np.eye(3)) / p; r = (B[0, 0] * (B[1, 1] * B[2, 2] - B[1, 2] * B[2, 1]) - B[0, 1] * (B[1, 0] * B[2, 2] - B[1, 2] * B[2, 0]) + B[0, 2] * (B[1, 0] * B[2, 1] - B[1, 1] * B[2, 0])) / 2; r = min(1., max(-1., r)); f = np.arccos(r) / 3
    e1 = q + 2 * p * np.cos(f); e3 = q + 2 * p * np.cos(f + 2 * np.pi / 3); return np.sqrt(max(e1, 0.)) + np.sqrt(max(3 * q - e1 - e3, 0.)) + np.sqrt(max(e3, 0.))
@njit(cache=False)
def lin(S, M):
    """part of the spread explained by a free linear map: trace(S M^-1 S^T); S target x list, M list x list"""
    w, V = np.linalg.eigh(M); t = 0.; top = w[2]
    for k in range(3):
        if w[k] > 1e-7 * top and top > 0: a = S @ np.ascontiguousarray(V[:, k]); t += (a ** 2).sum() / w[k]
    return t
@njit(parallel=True, cache=False)
def rings(mid, off, T, Syy):
    nl = len(off) - 1; K, n = T.shape[0], T.shape[1]; best = np.full((nl, K, 2), 1e18); at = np.zeros((nl, K, 2), np.int64); cnt = np.zeros(nl, np.int64)
    for l in prange(nl):
        m = mid[off[l]:off[l + 1]]
        for w in range(len(m) - n + 1):
            cnt[l] += 1; mu = np.zeros(3); M = np.zeros((3, 3))
            for i in range(n):
                for a in range(3): mu[a] += m[w + i, a]
            mu /= n
            for i in range(n):
                for a in range(3):
                    for b in range(3): M[a, b] += (m[w + i, a] - mu[a]) * (m[w + i, b] - mu[b])
            sx = M[0, 0] + M[1, 1] + M[2, 2]
            if sx < 1e-9: continue
            for k in range(K):
                S = np.zeros((3, 3))
                for i in range(n):
                    for a in range(3):
                        for b in range(3): S[a, b] += T[k, i, a] * (m[w + i, b] - mu[b])
                e = Syy[k] - nuc(S) ** 2 / sx; g = Syy[k] - lin(S, M)
                if e < best[l, k, 0]: best[l, k, 0] = e; at[l, k, 0] = w
                if g < best[l, k, 1]: best[l, k, 1] = g; at[l, k, 1] = w
    return best, at, cnt
@njit(cache=False)
def polar(G, sgn):
    U, s, Vt = np.linalg.svd(G); D = np.eye(3)
    d = np.linalg.det(U) * np.linalg.det(Vt); D[2, 2] = sgn * d; return U @ D @ Vt
@njit(cache=False)
def free(Hk, nf, start, SD, gate):
    """one common turn, size and middle of each face free. -> residual"""
    b = 1e18
    for sgn in (-1., 1.):
        G = Hk[start].copy()
        for it in range(6):
            Q = polar(G, sgn); G = np.zeros((3, 3)); t = 0.
            for f in range(nf):
                a = max((Q * Hk[f]).sum(), 0.); t += a * a; G += a * Hk[f]
            e = SD - t
            if e < b: b = e
            if e > gate: break
    return b
@njit(parallel=True, cache=False)
def squares(quad, off, T, LAB, Syy, SD, big, gate):
    """T (K, 7, 4, 3) minus its middle"""
    nl = len(off) - 1; K = T.shape[0]; best = np.full((nl, K, 3), 1e18); at = np.zeros((nl, K, 3), np.int64); cnt = np.zeros(nl, np.int64)
    for l in prange(nl):
        q = quad[off[l]:off[l + 1]]; P = np.zeros((7, 4, 3)); Hk = np.zeros((7, 3, 3))
        for w in range(len(q) - 6):
            bad = False
            for f in range(7):
                if np.isnan(q[w + f, 0, 0]): bad = True
            if bad: continue
            cnt[l] += 1; mu = np.zeros(3); M = np.zeros((3, 3))
            for f in range(7):
                for j in range(4):
                    for a in range(3): P[f, j, a] = q[w + f, j, a]; mu[a] += P[f, j, a] / 28
            P -= mu; loc = np.zeros((7, 3)); z = np.zeros(7)
            for f in range(7):
                for j in range(4):
                    for a in range(3):
                        loc[f, a] += P[f, j, a] / 4
                        for b in range(3): M[a, b] += P[f, j, a] * P[f, j, b]
                for j in range(4):
                    for a in range(3): z[f] += (P[f, j, a] - loc[f, a]) ** 2
            sx = M[0, 0] + M[1, 1] + M[2, 2]
            if sx < 1e-9 or z.min() < 1e-12: continue
            for k in range(K):
                for g in range(8):
                    S = np.zeros((3, 3)); Hk[:] = 0
                    for f in range(7):
                        for j in range(4):
                            i = LAB[g, j]
                            for a in range(3):
                                for b in range(3): S[a, b] += T[k, f, j, a] * P[f, i, b]; Hk[f, a, b] += T[k, f, j, a] * (P[f, i, b] - loc[f, b])
                        Hk[f] /= np.sqrt(z[f])
                    v = (Syy[k] - nuc(S) ** 2 / sx, Syy[k] - lin(S, M), free(Hk, 7, big[k], SD[k], gate[k]))
                    for x in range(3):
                        if v[x] < best[l, k, x]: best[l, k, x] = v[x]; at[l, k, x] = w * 8 + g
    return best, at, cnt
LAB = np.array([[(a + z * j) % 4 for j in range(4)] for z in (1, -1) for a in range(4)])
if __name__ == "__main__":
    T, Q, sn, S = targets(); files = sorted(glob.glob(H + "/w/lists-*.npz")); st = [json.load(open(f)) for f in sorted(glob.glob(H + "/w/stat-*.json"))]; tot = {k: sum(s[k] for s in st) for k in st[0]}; print("lists:", tot, flush=True)
    # C3: two planted sevens
    Z = np.load(files[0]); n = Z["n"]; k5 = np.minimum(n, 1000); o5 = np.r_[0, np.cumsum(k5)]; q = Z["quad"]; pl = []
    size = np.sqrt(((S - S.mean((0, 1))) ** 2).sum(2).mean()); fs = np.sqrt(((S - S.mean(1, keepdims=True)) ** 2).sum(2).mean(1))
    while len(pl) < 2:
        l = rng.integers(len(n))
        if k5[l] < 7: continue
        w = rng.integers(k5[l] - 6); p = q[o5[l] + w:o5[l] + w + 7].astype(float)
        if np.isnan(p).any() or min(np.ptp(x, 0).max() for x in p) < 1e-3 or np.linalg.matrix_rank((p - p.mean((0, 1))).reshape(-1, 3), tol=1e-3) < 3: continue
        u = np.linalg.qr(rng.normal(size=(3, 3)))[0]
        if len(pl) == 0: g = (p - p.mean((0, 1))) @ u; g *= size / np.sqrt((g ** 2).sum(2).mean())
        else: g = (p - p.mean(1, keepdims=True)) @ u; g *= (fs / np.sqrt((g ** 2).sum(2).mean(1)))[:, None, None]; g += S.mean(1, keepdims=True)
        pl.append(1); nm = "C3 planted, %s [%s @ %d]" % ("as listed" if len(pl) == 1 else "middles and sizes free", Z["names"][l], w); Q[nm] = g + rng.normal(size=g.shape) * sn / np.sqrt(3)
    kT, kQ = list(T), list(Q); A = np.array([T[k][0] - T[k][0].mean(0) for k in kT]); Sa = (A ** 2).sum((1, 2)); B = np.array([Q[k] - Q[k].mean((0, 1)) for k in kQ]); Sb = (B ** 2).sum((1, 2, 3)); D = B - B.mean(2, keepdims=True); SD = (D ** 2).sum((1, 2, 3)); big = (D ** 2).sum((2, 3)).argmax(1); gate = np.full(len(kQ), 28 * (6 * sn) ** 2)
    resA, resB = [], []; wA = wB = 0; t0 = time.time()
    for f in files:
        Z = np.load(f); n = Z["n"]; nm = Z["names"]; off = np.r_[0, np.cumsum(n)]; o5 = np.r_[0, np.cumsum(np.minimum(n, 1000))]
        b, a, w = rings(Z["mid"].astype(np.float64), off, A, Sa); wA += w.sum(); resA += [(nm[i], b[i], a[i]) for i in range(len(n)) if w[i]]
        b, a, w = squares(Z["quad"].astype(np.float64), o5, B, LAB, Sb, SD, big, gate); wB += w.sum(); resB += [(nm[i], b[i], a[i]) for i in range(len(n)) if w[i]]
        print("  read", os.path.basename(f), round(time.time() - t0), "s", file=sys.stderr, flush=True)
    print(f"\nRINGS: lists of 160 faces or more {len(resA)}, starts tried {wA}, fits {wA * 2} for each target"); m = lambda e, n: float(np.sqrt(max(e, 0) / n))
    for k, t in enumerate(kT):
        s = T[t][1]; sp = m(Sa[k], 160)
        for x, fn in enumerate(("F1 turn, shift, scale", "F2 free linear map")):
            r = sorted((m(b[k, x], 160), str(q), int(a[k, x])) for q, b, a in resA); ok = sum(v[0] <= max(1.5 * s, .25) for v in r); print(f"{t} | {fn} | spread {sp:.2f} noise {s:.3f} | lists within the limit {ok} | best:", "; ".join(f"{v[0]:.3f} = {v[0] / s:.2f} x, explained {1 - (v[0] / sp) ** 2:.1%} [{v[1]} @ {v[2]}]" for v in r[:3]))
    print(f"\nSQUARES: noise of a corner {sn:.3f}; lists {len(resB)}, starts tried {wB}, fits {wB * 24} for each target")
    for k, t in enumerate(kQ):
        for x, fn in enumerate(("F3 turn, shift, scale", "F4 free linear map", "F5 directions only")):
            r = sorted((m(b[k, x], 28), str(q), int(a[k, x])) for q, b, a in resB); ok = sum(v[0] <= max(1.5 * sn, .25) for v in r); print(f"{t} | {fn} | lists within the limit {ok} | best:", "; ".join(f"{v[0]:.2f} = {v[0] / sn:.2f} x [{v[1]} @ {v[2] // 8}, corners {LAB[v[2] % 8].tolist()}]" for v in r[:3]))
    print("\nF6 one step repeated:")
    for t in kQ[:7]:
        X = np.c_[Q[t][:6].reshape(-1, 3), np.ones(24)]; Y = Q[t][1:].reshape(-1, 3); e = np.sqrt(((Y - X @ np.linalg.lstsq(X, Y, rcond=None)[0]) ** 2).sum(1).mean()); print(f"   {t}: miss {e:.2f} = {e / sn / 2 ** .5:.2f} x (limit 1.5)")
