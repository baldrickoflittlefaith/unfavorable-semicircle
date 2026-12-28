"""One closed surface for a whole list of squares: a chain that counts (every square of the list takes one place in Remesh's order) and a minimum cut (inside or outside for each grid corner), in turn.
Method, settings and marks in CHECKS.txt. Run: python3 closed.py WORK/NAME FIRST LAST      starts FIRST to LAST; writes run-START.npz"""
from lists import *
import numba as nb, time
from scipy.sparse import coo_matrix, csr_matrix
from scipy.sparse.csgraph import maximum_flow, breadth_first_order
H = 120                                                   # half width of the band of numbers that are tried at each place
SET = dict(known=.05, free=.14, wild=1e-3, cost=2.0, rounds=5)     # squared errors in boxes: corner known from another square, corner not known; chance of a square that fits nothing; cost of a square without support

@nb.njit(cache=False)
def like(k, i, BOX, WIND, cor, V, N, own, O, n, sk, sf, wild, out):
    """how well square i of the list fits edge k, for both directions; wild when it does not"""
    t0 = 5.                                               # the same for every place of square i, so that chains that are behind and chains that are ahead stay comparable
    for q in range(4): t0 -= 0. if np.isnan(cor[i, q, 0]) else 1.5
    for w in range(2):
        t = 0.
        for q in range(4):
            if np.isnan(cor[i, q, 0]): continue
            f = BOX[k, WIND[w, q]]; p0 = f // (n * n) + .5 - O[0]; p1 = f // n % n + .5 - O[1]; p2 = f % n + .5 - O[2]
            c0, c1, c2 = cor[i, q, 0], cor[i, q, 1], cor[i, q, 2]
            r2 = p0 * p0 + p1 * p1 + p2 * p2; al = p0 * c0 + p1 * c1 + p2 * c2; d0 = r2 - al * al
            if al <= 0 or d0 > 4.: t += np.log(.01)
            else:
                v0, v1, v2, m = V[f, 0], V[f, 1], V[f, 2], N[f]
                if own[i] == k: v0 -= c0; v1 -= c1; v2 -= c2; m -= 1
                g = np.exp(-d0 / (2 * sf)) / sf
                if m > 0:
                    a = np.sqrt(v0 * v0 + v1 * v1 + v2 * v2) + 1e-12
                    d1 = ((v0 / a - c0) ** 2 + (v1 / a - c1) ** 2 + (v2 / a - c2) ** 2) * r2; s = sk * (1 + 1. / m) / 1.5
                    g = .8 * np.exp(-d1 / (2 * s)) / s * np.exp(-d0 / (6 * sf)) + .2 * g
                t += np.log(g + .01)
            if t < -25: break
        out[w] = np.log(np.exp(t) + wild) + t0
@nb.njit(cache=False)
def far(e, r2, ray, dev):
    """true if every corner of the square is more than two boxes from its color's ray, so that nothing has to be calculated"""
    al = e[0] * ray[0] + e[1] * ray[1] + e[2] * ray[2]; d = 2.75 + dev * (np.sqrt(r2) + 1); return dev >= 0 and (al <= 0 or r2 - al * al > d * d)
@nb.njit(cache=False)
def count(P, mid, BOX, WIND, cor, V, N, own, O, n, H, sk, sf, wild, E, r2, ray, dev, no):
    """forward and backward over all edges. P: chance beforehand of (inside low, inside high) for each edge. Gives the chance afterward, the likeliest number of the list, and its share"""
    K = len(P); T = len(cor); B = 2 * H + 1; F = np.zeros((K + 1, B)); post = np.zeros((K, 2)); num = np.full(K, -1, np.int32); sure = np.zeros(K, np.float32); L = np.empty(2)
    lo = mid - H; F[0, 0 - lo[0]] = 1.
    for k in range(K):
        d = lo[k + 1] - lo[k]; p0 = 1 - P[k, 0] - P[k, 1]; s = 0.
        for b in range(B):
            a = F[k, b]
            if a < 1e-290: continue
            i = lo[k] + b; c = b - d
            if 0 <= c < B: F[k + 1, c] += a * p0
            if i < T and 0 <= c + 1 < B:
                if far(E[k], r2[k], ray[i], dev[i]): F[k + 1, c + 1] += a * (P[k, 0] + P[k, 1]) * no[i]
                else: like(k, i, BOX, WIND, cor, V, N, own, O, n, sk, sf, wild, L); F[k + 1, c + 1] += a * (P[k, 0] * np.exp(L[0]) + P[k, 1] * np.exp(L[1]))
        for b in range(B): s += F[k + 1, b]
        if s <= 0: return post, num, sure, k
        F[k + 1] /= s
    G = np.zeros(B); G[T - lo[K]] = 1.; 
    if F[K, T - lo[K]] <= 0: return post, num, sure, -2
    for k in range(K - 1, -1, -1):
        d = lo[k + 1] - lo[k]; p0 = 1 - P[k, 0] - P[k, 1]; Q = np.zeros(B); s = 0.; best = 0.; tot = 0.; o0 = o1 = 0.
        for b in range(B):
            i = lo[k] + b; c = b - d; a = F[k, b]
            if a < 1e-290: continue
            if 0 <= c < B: Q[b] += p0 * G[c]
            tot += a * Q[b]
            if i < T and 0 <= c + 1 < B and G[c + 1] > 0:
                if far(E[k], r2[k], ray[i], dev[i]): x = P[k, 0] * no[i] * G[c + 1]; y = P[k, 1] * no[i] * G[c + 1]
                else: like(k, i, BOX, WIND, cor, V, N, own, O, n, sk, sf, wild, L); x = P[k, 0] * np.exp(L[0]) * G[c + 1]; y = P[k, 1] * np.exp(L[1]) * G[c + 1]
                Q[b] += x + y; o0 += a * x; o1 += a * y
                if a * (x + y) > best: best = a * (x + y); num[k] = i
        for b in range(B): s += Q[b]
        z = tot + o0 + o1
        if s <= 0 or z <= 0: return post, num, sure, -3 - k
        post[k, 0] = o0 / z; post[k, 1] = o1 / z; sure[k] = best / z; G = Q / s
    return post, num, sure, -1

M = 65 ** 3; wall = np.zeros((65, 65, 65), bool); wall[[0, 64]] = wall[:, [0, 64]] = wall[:, :, [0, 64]] = True; wall = wall.ravel()
def cut(a, b):
    """the cheapest inside: a = cost of an edge with its low end inside, b = with its high end inside; a + b >= 0"""
    low = a + b < 0; a, b = np.where(low & (a > b), -b, a), np.where(low & (b >= a), -a, b); S = 100.; w = np.round((a + b) * S).astype(np.int64)
    un = np.zeros(M, np.int64); bb = np.round(b * S).astype(np.int64); np.add.at(un, LO, -bb); np.add.at(un, HI, bb)      # cost of being inside
    un[wall] = 10 ** 6; s, t = M, M + 1; i = np.arange(M); g = un < 0; h = un > 0; e = w > 0
    C = coo_matrix((np.concatenate([w[e], -un[g], un[h]]).astype(np.int32), (np.concatenate([LO[e], np.full(g.sum(), s), i[h]]), np.concatenate([HI[e], i[g], np.full(h.sum(), t)]))), (M + 2, M + 2)).tocsr()
    f = maximum_flow(C, s, t); r = C - f.flow; r.data[r.data < 0] = 0; r.eliminate_zeros(); o = breadth_first_order(r, s, return_predecessors=False); ins = np.zeros(M + 2, bool); ins[o] = True; return ins[:M]
def near(ins):
    x = ins.reshape(65, 65, 65); d = np.zeros_like(x); 
    for a in range(3): e = np.diff(x.astype(np.int8), axis=a) != 0; s = [slice(None)] * 3; s[a] = slice(1, None); d[tuple(s)] |= e; s[a] = slice(0, -1); d[tuple(s)] |= e
    return d.ravel()
def corners(c):
    ok = (c >= 12).all(1); u = np.where(ok[:, None], c / np.linalg.norm(c, axis=1, keepdims=True).clip(1e-9), np.nan).reshape(-1, 6, 3)
    with np.errstate(all="ignore"):
        import warnings; warnings.simplefilter("ignore"); cor = np.stack([np.nanmean(u[:, [0, 5]], 1), u[:, 1], np.nanmean(u[:, [2, 3]], 1), u[:, 4]], 1)
    return cor / np.linalg.norm(cor, axis=2, keepdims=True)
def known(own, wd, cor):
    w = np.where(own >= 0)[0]; f = BOX[own[w][:, None], WIND[wd[w]]]; ok = np.isfinite(cor[w, :, 0]); V = np.zeros((n**3, 3)); N = np.zeros(n**3); np.add.at(V, f[ok], cor[w][ok]); np.add.at(N, f[ok], 1); return V, N
@nb.njit
def slope(m, T):                                          # the number grows by at most one from one place to the next
    a = m.copy(); b = m.copy(); K = len(m); a[0] = 0; b[-1] = T
    for k in range(1, K): a[k] = min(m[k], a[k - 1] + 1)
    for k in range(K - 2, -1, -1): b[k] = max(m[k], b[k + 1] - 1)
    return (a + b) // 2
def middle(own):
    """number of the list expected at each place, from the squares that are placed"""
    w = np.where(own >= 0)[0]; m = np.round(np.interp(np.arange(NK + 1), np.concatenate([[-1], own[w], [NK]]), np.concatenate([[0], w + .5, [len(own)]]))).astype(np.int64); return slope(m, len(own))
def solve(c, face, rank, wd01, seed, st=SET, say=True, counting=True):
    cor = corners(c); T = len(cor); rng = np.random.default_rng(seed); keep = rng.random(len(face)) < .6; own = np.full(T, -1); wd = np.zeros(T, int); own[face[keep]] = rank[keep]; wd[face[keep]] = wd01[keep]; o = O + rng.uniform(-.1, .1, 3)
    P = np.full((NK, 2), .003); w = own >= 0; P[own[w], wd[w]] = .6; ins = None; 
    lit = np.isfinite(cor[:, :, 0]); ray = np.where(lit[..., None], cor, 0).sum(1); ray /= np.linalg.norm(ray, axis=1, keepdims=True).clip(1e-9); dev = np.where(lit, np.linalg.norm(np.where(lit[..., None], cor, 0) - ray[:, None], axis=2), 0).max(1); dev[~lit.any(1)] = -1
    m = lit.sum(1); no = (.01 ** m + st["wild"]) * np.exp(5 - 1.5 * (m)); E = EDGE[:, 1:] + .5 * STEP[AX] - o; r2 = (E * E).sum(1)
    for t in range(st["rounds"]):
        t0 = time.time(); V, N = known(own, wd, cor); mid = middle(own)
        post, num, sure, bad = count(P, mid, BOX, WIND, cor, V, N, own, o, n, H, st["known"], st["free"], st["wild"], E, r2, ray, dev, no); t1 = time.time()
        if bad != -1: raise SystemExit(f"the chain breaks at {bad}")
        L = np.log(post.clip(1e-9, 1 - 1e-9) / (1 - post).clip(1e-9)) - np.log(P / (1 - P))          # what the count and the colors add
        a = (st["cost"] - L).clip(-12, 12); ins = cut(a[:, 0], a[:, 1])
        act = np.where(ins[LO] != ins[HI])[0]; dr = ins[HI[act]].astype(int); q = near(ins); P = np.where((q[LO] | q[HI])[:, None], .01, .001) * np.ones((1, 2)); P[act, dr] = .8; P[act, 1 - dr] = 1e-4
        good = (sure[act] > .5) & (post[act, dr] > .5); own[:] = -1; own[num[act[good]]] = act[good]; wd[num[act[good]]] = dr[good]
        w = np.where(own >= 0)[0]; bads = np.where(np.diff(own[w]) <= 0)[0]; own[w[bads]] = -1
        if say: print(f"  start {seed} round {t}: squares of the closed surface {len(act)}, placed {(own >= 0).sum()}, by the chain alone {(post.sum(1) > .5).sum()}; {t1 - t0:.0f} and {time.time() - t1:.0f} s", flush=True)
    return own, wd, ins
def start(W):
    if not (W / "fond-fill.npz").exists():                # shuffled list only: fond_fill.py does not come to an end there, so the squares of fond_place.py are the start
        z = np.load(W / "fond-place.npz"); p = z["lo"] + 1; p[np.arange(len(p)), z["ax"]] -= 1; r = R[z["ax"], p[:, 0], p[:, 1], p[:, 2]]; two = np.unique(z["wd"]); return z["face"][r >= 0], r[r >= 0], (z["wd"] == two[-1])[r >= 0].astype(int)
    z = np.load(W / "fond-fill.npz"); return z["face"], z["rank"], (z["wd"] == 7).astype(int)
if __name__ == "__main__":
    W = pathlib.Path(sys.argv[1]); l = np.load(W / "list.npz"); a, b = int(sys.argv[2]), int(sys.argv[3])
    for s in range(a, b + 1):
        try: own, wd, ins = solve(l["c"], *start(W), s)
        except SystemExit as e: print(f"  start {s}: {e}; it counts as a start in which nothing is placed", flush=True); own, wd, ins = np.full(7600, -1), np.zeros(7600, int), np.zeros(M, bool)
        np.savez_compressed(W / f"run-{s}.npz", own=own, wd=wd, inside=np.packbits(ins))
        if "truth" in l: t = l["truth"]; I = l["inside"]; print(f"  squares right {(own == t).sum()}, wrong {((own != t) & (own >= 0)).sum()}; grid corners inside: true {I.sum()}, found {ins.sum()}, both {(I & ins).sum()}", flush=True)
