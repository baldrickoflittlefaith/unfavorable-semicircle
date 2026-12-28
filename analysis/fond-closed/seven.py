"""The last step for another number of halvings: FOND with 10% of its squares hidden, solved for six and for seven halvings from the same simple start, the longest rising chain of fond_order.py. Added December 26, 2026 (see CHECKS.txt).
Run: python3 seven.py WORK HALVINGS FIRST LAST      WORK/fond-hidden/list.npz comes from lists.py. The band is worked through in pieces, so that seven halvings fit into 3 GB."""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import sys, pathlib, time, contextlib, io, numpy as np, numba as nb
W = pathlib.Path(sys.argv[1]) / "fond-hidden"; D = int(sys.argv[2]); a0, b0 = int(sys.argv[3]), int(sys.argv[4]); sys.argv = sys.argv[:1]
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path[:0] = [str(ROOT / "analysis/mnat-repo/solids"), str(ROOT / "analysis/remesh-order"), str(ROOT / "analysis/fond-closed")]
from rule import remesh
import fond_load; l = np.load(W / "list.npz"); whole = fond_load.colours(); fond_load.colours = lambda: l["c"].copy()
with contextlib.redirect_stdout(io.StringIO()): import fond_order as fo
import closed as cl
from closed import like, far, corners, slope
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import maximum_flow, breadth_first_order
n = 2 ** D; O = cl.O * 2. ** (D - 6); R = remesh(D); NK = int(R.max()) + 1; G = n + 1; M = G ** 3; T = 7600; H = 120
EDGE = np.empty((NK, 4), np.int32); q = np.argwhere(R >= 0).astype(np.int32); EDGE[R[R >= 0]] = q; del q
AX = EDGE[:, 0]; STEP = np.eye(3, dtype=np.int32); LO = ((EDGE[:, 1].astype(np.int64) * G) + EDGE[:, 2]) * G + EDGE[:, 3]; HI = LO + np.array([G * G, G, 1])[AX]; LOW = EDGE[:, 1:].copy(); m = np.arange(NK)
for t in (1, 2): LOW[m, (AX + t) % 3] -= 1
BOX = np.empty((NK, 4), np.int64)
for j in range(4): b = LOW + cl.RING[AX, j]; BOX[:, j] = (b[:, 0] * n + b[:, 1]) * n + b[:, 2]
del LOW, b, m
@nb.njit
def count(P, mid, BOX, WIND, cor, V, N, own, O, n, H, sk, sf, wild, E, r2, ray, dev, no, S=2048):
    """as count() in closed.py; the forward pass is kept only every S places and repeated piece by piece"""
    K = len(P); T = len(cor); B = 2 * H + 1; lo = mid - H; J = (K + S - 1) // S; keep = np.zeros((J, B)); L = np.empty(2); post = np.zeros((K, 2), np.float32); num = np.full(K, -1, np.int32); sure = np.zeros(K, np.float32); f = np.zeros(B); f[-lo[0]] = 1.; F = np.zeros((S + 1, B)); G = np.zeros(B)
    for turn in range(J + J):
        j = turn if turn < J else 2 * J - 1 - turn
        if turn < J: keep[j] = f
        else: f = keep[j].copy()
        k0 = j * S; k1 = min(K, k0 + S); F[:] = 0; F[0] = f
        for k in range(k0, k1):
            d = lo[k + 1] - lo[k]; p0 = 1 - P[k, 0] - P[k, 1]; x = F[k - k0]; y = F[k - k0 + 1]
            for b in range(B):
                a = x[b]
                if a < 1e-290: continue
                i = lo[k] + b; c = b - d
                if 0 <= c < B: y[c] += a * p0
                if i < T and 0 <= c + 1 < B:
                    if far(E[k], r2[k], ray[i], dev[i]): y[c + 1] += a * (P[k, 0] + P[k, 1]) * no[i]
                    else: like(k, i, BOX, WIND, cor, V, N, own, O, n, sk, sf, wild, L); y[c + 1] += a * (P[k, 0] * np.exp(L[0]) + P[k, 1] * np.exp(L[1]))
            s = y.sum()
            if s <= 0: return post, num, sure, k
            y /= s
        f = F[k1 - k0].copy()
        if turn == J - 1:
            if f[T - lo[K]] <= 0: return post, num, sure, -2
            G[T - lo[K]] = 1.
        if turn < J: continue
        for k in range(k1 - 1, k0 - 1, -1):
            d = lo[k + 1] - lo[k]; p0 = 1 - P[k, 0] - P[k, 1]; Q = np.zeros(B); best = tot = o0 = o1 = 0.
            for b in range(B):
                i = lo[k] + b; c = b - d; a = F[k - k0, b]
                if a < 1e-290: continue
                if 0 <= c < B: Q[b] += p0 * G[c]
                tot += a * Q[b]
                if i < T and 0 <= c + 1 < B and G[c + 1] > 0:
                    if far(E[k], r2[k], ray[i], dev[i]): x0 = P[k, 0] * no[i] * G[c + 1]; y0 = P[k, 1] * no[i] * G[c + 1]
                    else: like(k, i, BOX, WIND, cor, V, N, own, O, n, sk, sf, wild, L); x0 = P[k, 0] * np.exp(L[0]) * G[c + 1]; y0 = P[k, 1] * np.exp(L[1]) * G[c + 1]
                    Q[b] += x0 + y0; o0 += a * x0; o1 += a * y0
                    if a * (x0 + y0) > best: best = a * (x0 + y0); num[k] = i
            z = tot + o0 + o1; s = Q.sum()
            if s <= 0 or z <= 0: return post, num, sure, -3 - k
            post[k, 0] = o0 / z; post[k, 1] = o1 / z; sure[k] = best / z; G = Q / s
    return post, num, sure, -1
cl.M, cl.LO, cl.HI, cl.BOX, cl.n = M, LO, HI, BOX, n; w = np.zeros((G, G, G), bool); w[[0, n]] = w[:, [0, n]] = w[:, :, [0, n]] = True; cl.wall = w.ravel()
def near(ins):
    x = ins.reshape(G, G, G); d = np.zeros_like(x)
    for a in range(3): e = np.diff(x.astype(np.int8), axis=a) != 0; s = [slice(None)] * 3; s[a] = slice(1, None); d[tuple(s)] |= e; s[a] = slice(0, -1); d[tuple(s)] |= e
    return d.ravel()
extra = .03 * (4. ** (D - 6) - 1); sk, sf = cl.SET["known"] + extra, cl.SET["free"] + extra                # the error of the video grows with the number of boxes
cor = corners(l["c"]); idx = np.where(fo.use)[0]; m_, out, E6, L6 = fo.share(fo.ray[fo.use], O, R); w = np.where(out >= 0)[0]; e = E6[w, out[w]]; ax = e // n**3; lo = np.stack([e // n**2 % n, e // n % n, e % n], 1) + 1; lo[np.arange(len(lo)), ax] -= 1; face0, rank0 = idx[w], R[ax, lo[:, 0], lo[:, 1], lo[:, 2]]
print(f"{D} halvings: {NK} places, start from a chain of {len(face0)} squares", flush=True); lit = np.isfinite(cor[:, :, 0]); cz = np.where(lit[..., None], cor, 0); ray = cz.sum(1); ray /= np.linalg.norm(ray, axis=1, keepdims=True).clip(1e-9); dev = np.where(lit, np.linalg.norm(cz - ray[:, None], axis=2), 0).max(1); dev[~lit.any(1)] = -1; no = (.01 ** lit.sum(1) + cl.SET["wild"]) * np.exp(5 - 1.5 * lit.sum(1))
full = corners(whole); h = l["hidden"]
for seed in range(a0, b0 + 1):
    rng = np.random.default_rng(seed); keep = rng.random(len(face0)) < .6; own = np.full(T, -1); wd = np.zeros(T, int); own[face0[keep]] = rank0[keep]; o = O + rng.uniform(-.1, .1, 3) * 2. ** (D - 6); E = (EDGE[:, 1:] + .5 * STEP[AX] - o); r2 = (E * E).sum(1); scale = 762048 / NK
    P = np.full((NK, 2), .003 * scale); w = own >= 0; P[own[w]] = .3; V = np.zeros((n**3, 3)); N = np.zeros(n**3)
    for t in range(8):
        w = np.where(own >= 0)[0]; mid = np.round(np.interp(np.arange(NK + 1), np.concatenate([[-1], own[w], [NK]]), np.concatenate([[0], w + .5, [T]]))).astype(np.int64); mid = slope(mid, T)
        if t: V, N = (lambda f, ok: (np.stack([np.bincount(f[ok], cor[w][ok][:, a], n**3) for a in range(3)], 1), np.bincount(f[ok], minlength=n**3).astype(float)))(BOX[own[w][:, None], cl.WIND[wd[w]]], lit[w])
        post, num, sure, bad = count(P, mid, BOX, cl.WIND, cor, V, N, own if t else np.full(T, -1), o, n, H, sk, sf, cl.SET["wild"], E, r2, ray, dev, no)
        if bad != -1: print(f"  start {seed}: the chain breaks at {bad}", flush=True); break
        L = np.log(post.clip(1e-9, 1 - 1e-6) / (1 - post).clip(1e-9)) - np.log(P / (1 - P)); a = (cl.SET["cost"] - L).clip(-12, 12); ins = cl.cut(a[:, 0], a[:, 1]); act = np.where(ins[LO] != ins[HI])[0]; dr = ins[HI[act]].astype(int); q = near(ins)
        P = np.where((q[LO] | q[HI])[:, None], .01, .001 * scale) * np.ones((1, 2)); P[act, dr] = .8; P[act, 1 - dr] = 1e-4; good = (sure[act] > .5) & (post[act, dr] > .5); own[:] = -1; own[num[act[good]]] = act[good]; wd[num[act[good]]] = dr[good]; w = np.where(own >= 0)[0]; own[w[np.where(np.diff(own[w]) <= 0)[0]]] = -1
        s = own[h] >= 0; f = BOX[own[h][s][:, None], cl.WIND[wd[h][s]]]; X = np.stack([f // n**2, f // n % n, f % n], 2) + .5 - O; X /= np.linalg.norm(X, axis=2, keepdims=True); ok = np.isfinite(full[h][s][:, :, 0]); ang = np.degrees(np.arccos(np.clip((np.where(ok[..., None], full[h][s], 0) * X).sum(2), -1, 1)))[ok]
        print(f"  start {seed} round {t}: closed surface {len(act)} squares, placed {(own >= 0).sum()}; hidden squares predicted {s.mean():.4f}, their colors off by {np.median(ang) if len(ang) else -1:.2f} degrees (median), under 1.5 degrees {(ang < 1.5).mean() if len(ang) else 0:.4f}", flush=True)
