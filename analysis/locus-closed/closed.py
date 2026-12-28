"""One closed surface for a whole list of squares with whole colors: the chain that counts and the minimum cut of analysis/fond-closed/closed.py, in turn. The chain is worked in blocks of the order.
Method, settings and marks in CHECKS.txt. Run: python3 closed.py WORK NAME KEY FIRST LAST [variant]      KEY: P (all copies), A or B (halves). Writes WORK/runs/NAME-KEY-variant-START.npz"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import sys, os, pathlib, time, numpy as np, numba as nb
from scipy.ndimage import gaussian_filter
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import maximum_flow, breadth_first_order
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; os.chdir(ROOT); sys.path[:0] = [str(ROOT / "analysis/remesh-order")]
import rule, fit; from corners import NODE, LIST
T0 = float(os.environ.get("T0", 11.5))                                                 # the same for every square: chains that are behind and chains that are ahead stay comparable, as in fond-closed
OFF = np.array([[NODE[d][LIST[s]] for s in (0, 1)] for d in range(3)]).astype(np.int64); BLOCK = 100000
SET = dict(mid=.08, cor=.03, shrink=.58, free=.06, wild=-16., cost=1.0, keep=3., H=120, rounds=4)      # squared errors in boxes, one axis: middle of a square, a corner against its middle; share of a side left by the video; corner of a box not known; log chance of a square that fits nothing
class Grid:
    def __init__(g, D):
        g.n = n = 2 ** D; R = rule.remesh(D); g.NK = int(R.max()) + 1; q = np.argwhere(R >= 0).astype(np.int32); g.E = np.empty((g.NK, 4), np.int32); g.E[R[tuple(q.T)]] = q; g.R = R; c = lambda p: (p[:, 0].astype(np.int64) * (n + 1) + p[:, 1]) * (n + 1) + p[:, 2]
        g.LO = c(g.E[:, 1:]).astype(np.int32); g.HI = c(g.E[:, 1:] + np.eye(3, dtype=np.int32)[g.E[:, 0]]).astype(np.int32); g.M = (n + 1) ** 3; w = np.zeros((n + 1,) * 3, bool); w[[0, n]] = w[:, [0, n]] = w[:, :, [0, n]] = True; g.wall = w.ravel()
    def boxes(g, k, w): b = g.E[k, 1:][:, None] + OFF[g.E[k, 0], w]; return (b[..., 0] * g.n + b[..., 1]) * g.n + b[..., 2]
    def middle(g, k): return g.E[k, 1:] + .5 * np.eye(3)[g.E[k, 0]]
@nb.njit
def like(E, k, i, n, m, d, blank, V, N, own, wd, OFF, S, out, v):
    """log of the chance of square i on edge k, for both sides; S: mid, cor, shrink, free, wild"""
    if blank[i]: out[0] = out[1] = 4.; return
    a = E[k, 0]; x, y, z = E[k, 1], E[k, 2], E[k, 3]; t = (m[i, 0] - x - (.5 if a == 0 else 0)) ** 2 + (m[i, 1] - y - (.5 if a == 1 else 0)) ** 2 + (m[i, 2] - z - (.5 if a == 2 else 0)) ** 2
    if t > 5.: out[0] = out[1] = S[4] + T0; return
    eo = S[0] + S[1] / S[2] ** 2
    for w in range(2):
        u = 0.; c0 = c1 = c2 = 0.
        for q in range(4):
            X, Y, Z = x + OFF[a, w, q, 0], y + OFF[a, w, q, 1], z + OFF[a, w, q, 2]; f = (X * n + Y) * n + Z; s0, s1, s2, c = V[f, 0], V[f, 1], V[f, 2], N[f]
            if own[i] == k:
                for r in range(4):
                    if OFF[a, wd[i], r, 0] == OFF[a, w, q, 0] and OFF[a, wd[i], r, 1] == OFF[a, w, q, 1] and OFF[a, wd[i], r, 2] == OFF[a, w, q, 2]: s0 -= m[i, 0] + d[i, r, 0] / S[2]; s1 -= m[i, 1] + d[i, r, 1] / S[2]; s2 -= m[i, 2] + d[i, r, 2] / S[2]; c -= 1
            h = 1 / (c / eo + 1 / S[3]); u += h / 4; v[q, 0] = (s0 / eo + (X + .5) / S[3]) * h; v[q, 1] = (s1 / eo + (Y + .5) / S[3]) * h; v[q, 2] = (s2 / eo + (Z + .5) / S[3]) * h; c0 += v[q, 0] / 4; c1 += v[q, 1] / 4; c2 += v[q, 2] / 4
        vm = S[0] + u / 4; t = -.5 * ((m[i, 0] - c0) ** 2 + (m[i, 1] - c1) ** 2 + (m[i, 2] - c2) ** 2) / vm - 1.5 * np.log(vm); vs = S[1] + S[2] ** 2 * u * .75; e = 0.
        for q in range(4): e += (d[i, q, 0] - S[2] * (v[q, 0] - c0)) ** 2 + (d[i, q, 1] - S[2] * (v[q, 1] - c1)) ** 2 + (d[i, q, 2] - S[2] * (v[q, 2] - c2)) ** 2
        t += -.5 * e / vs - 4.5 * np.log(vs) - 1.5 * np.log(1 / S[0]) - 4.5 * np.log(1 / S[1]); out[w] = np.log(np.exp(t) + np.exp(S[4])) + T0
@nb.njit
def forward(F, k0, k1, table, lo, P, T, E, n, m, d, blank, V, N, own, wd, OFF, S):
    """row k0 is given in F[0]; table: keep every row, else only the last, which is written to F[0]. Rows are scaled to a sum of 1"""
    B = F.shape[1]; L = np.empty(2); v_ = np.empty((4, 3)); a = F[0].copy(); wf = np.exp(S[4] + T0); eb = np.exp(4.)
    for k in range(k0, k1):
        s = lo[k + 1] - lo[k]; p0 = 1 - P[k, 0] - P[k, 1]; p1 = P[k, 0] + P[k, 1]; b = np.zeros(B); a_ = E[k, 0]; x, y, z = E[k, 1] + (.5 if a_ == 0 else 0), E[k, 2] + (.5 if a_ == 1 else 0), E[k, 3] + (.5 if a_ == 2 else 0)
        for j in range(B):
            q = a[j]
            if q < 1e-290: continue
            i = lo[k] + j; c = j - s
            if 0 <= c < B: b[c] += q * p0
            if i < T and 0 <= c + 1 < B:
                if blank[i]: b[c + 1] += q * p1 * eb
                elif (m[i, 0] - x) ** 2 + (m[i, 1] - y) ** 2 + (m[i, 2] - z) ** 2 > 5.: b[c + 1] += q * p1 * wf
                else: like(E, k, i, n, m, d, blank, V, N, own, wd, OFF, S, L, v_); b[c + 1] += q * (P[k, 0] * np.exp(L[0]) + P[k, 1] * np.exp(L[1]))
        t = b.sum()
        if t <= 0: return k
        a = b / t
        if table: F[k + 1 - k0] = a
    if not table: F[0] = a
    return -1
@nb.njit
def backward(F, G, k0, k1, lo, P, T, E, n, m, d, blank, V, N, own, wd, OFF, S, post, num, sure):
    B = F.shape[1]; L = np.empty(2); v_ = np.empty((4, 3)); wf = np.exp(S[4] + T0); eb = np.exp(4.)
    for k in range(k1 - 1, k0 - 1, -1):
        s = lo[k + 1] - lo[k]; p0 = 1 - P[k, 0] - P[k, 1]; Q = np.zeros(B); tot = best = o0 = o1 = 0.; a_ = E[k, 0]; x, y, z = E[k, 1] + (.5 if a_ == 0 else 0), E[k, 2] + (.5 if a_ == 1 else 0), E[k, 3] + (.5 if a_ == 2 else 0)
        for j in range(B):
            a = F[k - k0, j]
            if a < 1e-290: continue
            i = lo[k] + j; c = j - s
            if 0 <= c < B: Q[j] += p0 * G[c]
            tot += a * Q[j]
            if i < T and 0 <= c + 1 < B and G[c + 1] > 0:
                if blank[i]: u = P[k, 0] * eb * G[c + 1]; v = P[k, 1] * eb * G[c + 1]
                elif (m[i, 0] - x) ** 2 + (m[i, 1] - y) ** 2 + (m[i, 2] - z) ** 2 > 5.: u = P[k, 0] * wf * G[c + 1]; v = P[k, 1] * wf * G[c + 1]
                else: like(E, k, i, n, m, d, blank, V, N, own, wd, OFF, S, L, v_); u = P[k, 0] * np.exp(L[0]) * G[c + 1]; v = P[k, 1] * np.exp(L[1]) * G[c + 1]
                Q[j] += u + v; o0 += a * u; o1 += a * v
                if a * (u + v) > best: best = a * (u + v); num[k] = i
        t = tot + o0 + o1; r = Q.sum()
        if t <= 0 or r <= 0: return k
        post[k, 0] = o0 / t; post[k, 1] = o1 / t; sure[k] = best / t; G[:] = Q / r
    return -1
def count(g, P, mid, T, m, d, blank, V, N, own, wd, S, H, block=None):
    """the chain, forward once with the borders of the blocks kept, then block by block backward"""
    block = block or BLOCK; B = 2 * H + 1; lo = mid - H; K = g.NK; at = list(range(0, K, block)) + [K]; keep = np.zeros((len(at), B)); keep[0, -lo[0]] = 1.; a = (lo, P, T, g.E, g.n, m, d, blank, V, N, own, wd, OFF, S)
    for j in range(len(at) - 1):
        F = keep[j:j + 1].copy(); bad = forward(F, at[j], at[j + 1], False, *a)
        if bad >= 0: raise SystemExit(f"the chain breaks at {bad}")
        keep[j + 1] = F[0]
    if os.environ.get("DBG"): print([(int((x > 0).sum()), int(np.argmax(x)) - H) for x in keep])
    if keep[-1, T - lo[K]] <= 0: raise SystemExit("the chain does not end at the right number")
    G = np.zeros(B); G[T - lo[K]] = 1.; post = np.zeros((K, 2)); num = np.full(K, -1, np.int32); sure = np.zeros(K, np.float32); F = np.empty((min(block, K) + 1, B))
    for j in range(len(at) - 2, -1, -1):
        F[0] = keep[j]; forward(F, at[j], at[j + 1], True, *a); bad = backward(F, G, at[j], at[j + 1], *a, post, num, sure)
        if bad >= 0: raise SystemExit(f"the chain breaks on the way back at {bad}")
    return post, num, sure
def cut(g, a, b):
    """the cheapest inside: a = cost of an edge with its low end inside, b = with its high end inside; as in fond-closed"""
    M = g.M; low = a + b < 0; a, b = np.where(low & (a > b), -b, a), np.where(low & (b >= a), -a, b); w = np.round((a + b) * 100).astype(np.int32); un = np.zeros(M, np.int64); bb = np.round(b * 100).astype(np.int64); np.add.at(un, g.LO, -bb); np.add.at(un, g.HI, bb); un[g.wall] = 10 ** 6
    s, t = M, M + 1; i = np.arange(M, dtype=np.int32); u = un < 0; h = un > 0; e = w > 0
    C = coo_matrix((np.concatenate([w[e], (-un[u]).astype(np.int32), un[h].astype(np.int32)]), (np.concatenate([g.LO[e], np.full(u.sum(), s, np.int32), i[h]]), np.concatenate([g.HI[e], i[u], np.full(h.sum(), t, np.int32)]))), (M + 2, M + 2)).tocsr()
    f = maximum_flow(C, s, t).flow; r = C - f; del C, f; r.data[r.data < 0] = 0; r.eliminate_zeros(); o = breadth_first_order(r, s, return_predecessors=False); ins = np.zeros(M + 2, bool); ins[o] = True; return ins[:M]
@nb.njit
def slope(m, T):
    a = m.copy(); b = m.copy(); K = len(m); a[0] = 0; b[-1] = T
    for k in range(1, K): a[k] = min(m[k], a[k - 1] + 1)
    for k in range(K - 2, -1, -1): b[k] = max(m[k], b[k + 1] - 1)
    return (a + b) // 2
def expected(g, own):
    w = np.where(own >= 0)[0]; return slope(np.round(np.interp(np.arange(g.NK + 1), np.concatenate([[-1], own[w], [g.NK]]), np.concatenate([[0], w + .5, [len(own)]]))).astype(np.int64), len(own))
def known(g, own, wd, m, d, blank, shrink):
    w = np.where((own >= 0) & ~blank)[0]; f = g.boxes(own[w], wd[w]).ravel(); X = (m[w][:, None] + d[w] / shrink).reshape(-1, 3); N = np.bincount(f, minlength=g.n**3).astype(np.float32); return np.stack([np.bincount(f, X[:, a], g.n**3) for a in range(3)], 1).astype(np.float32), N
def density(g, m, blank):
    """share of the edges near each edge that carry a square, from the middles alone"""
    x = np.zeros((g.n,) * 3, np.float32); q = np.floor(m[~blank]).astype(int).clip(0, g.n - 1); np.add.at(x, tuple(q.T), len(m) / (~blank).sum()); x = gaussian_filter(x, 1.) / 3; q = g.E[:, 1:]; return np.clip(x[tuple(q.T)], 5e-4, .45).astype(float)
def side(g, k, d):
    """the likelier side for a square on edge k, from its corners"""
    a = g.E[k, 0]; T = OFF[a] + .5 - .5 * np.eye(3)[a][:, None, None]; return np.einsum("iqa,iwqa->iw", d, T).argmax(1)
def place(X, p, D, corner=0.):
    """corners in boxes: turned, moved and scaled by the seven numbers of the cube"""
    s = X.shape; return fit.put(X.reshape(-1, 3).astype(float), p, 7).reshape(s)
def cube(X, blank, D):
    """the seven numbers, fitted to the order alone (analysis/remesh-order/fit.py). The first eighth of the order at seven halvings is the whole order at six"""
    return fit.fit(X[~blank].mean(1).astype(float), rule.remesh(7), 7)
def solve(g, u, blank, seed, st=SET, say=print, full=False):
    """u: squares x 4 corners x 3, in boxes"""
    rng = np.random.default_rng(seed); u = u + rng.uniform(-.1, .1, 3); m = u.mean(1); d = u - m[:, None]; T = len(u); m[blank] = 0; d[blank] = 0; S = np.array([st[k] for k in ("mid", "cor", "shrink", "free", "wild")]); own = np.full(T, -1); wd = np.zeros(T, np.int64); w = np.where(~blank)[0]
    e, _ = rule.chain(m[w], g.R, 1., 1, 1); ok = e >= 0; k = g.R.ravel()[e[ok]]; j = w[ok]; keep = rng.random(len(j)) < .6; own[j[keep]] = k[keep]; wd[j[keep]] = side(g, k[keep], d[j[keep]]); rho = density(g, m, blank); P = np.stack([rho / 2] * 2, 1); w = own >= 0; P[own[w], wd[w]] = np.maximum(P[own[w], wd[w]], .5); P[own[w], 1 - wd[w]] = .1
    say(f"  start {seed}: first chain {ok.sum()} of {T}")
    for t in range(st["rounds"]):
        t0 = time.time(); V, N = known(g, own, wd, m, d, blank, st["shrink"]); post, num, sure = count(g, P, expected(g, own), T, m, d, blank, V, N, own, wd, S, st["H"]); t1 = time.time()
        L = np.log(post.clip(1e-9, 1 - 1e-9) / (1 - post).clip(1e-9)) - np.log(P / (1 - P)); pr = np.log(rho / (1 - rho)); c = st["cost"] * np.clip(-pr, .5, 4)[:, None]; a = (c - L).clip(-12, 12); ins = cut(g, a[:, 0], a[:, 1]); act = np.where(ins[g.LO] != ins[g.HI])[0]; dr = ins[g.HI[act]].astype(int)
        P = 1 / (1 + np.exp(-(pr - st["keep"]))); P = np.stack([P, P], 1); q = 1 / (1 + np.exp(-(pr[act] + st["keep"]))); P[act, dr] = q.clip(.3, .9); P[act, 1 - dr] = 1e-3; P = P.clip(1e-4, .95)
        good = (sure[act] > .5) & (post[act, dr] > .5); own[:] = -1; own[num[act[good]]] = act[good]; wd[num[act[good]]] = dr[good]; w = np.where(own >= 0)[0]; own[w[np.where(np.diff(own[w]) <= 0)[0]]] = -1
        say(f"  start {seed} round {t}: squares of the closed surface {len(act)}, placed {(own >= 0).sum()}, by the chain alone {(post.sum(1) > .5).sum()}; {t1 - t0:.0f} and {time.time() - t1:.0f} s")
        if full: full(t, own, wd, ins, act)
    return own, wd, ins
def hide(T):
    """M1: a tenth of ALL squares, half as single squares, half in runs of 100"""
    r = np.random.default_rng(7); run = np.zeros(T, bool); c = r.permutation(T // 100)[:round(T * .05 / 100)] * 100; run[(c[:, None] + np.arange(100)).ravel()] = True; one = np.zeros(T, bool); one[r.permutation(np.where(~run)[0])[:round(T * .05)]] = True; return one, run
def errors(z, key):
    """squared errors in boxes from the two halves of the copies; the factors were read off the practice list Q1, whose true places are known"""
    d = (z["A"].astype(float) - z["B"]) / 2 / fit.H; m = d.mean(1); e = d - m[:, None]; return dict(mid=float(np.nanvar(m, 0).mean() * (2 if key == "P" else 3)), cor=float(np.nanvar(e, (0, 1)).mean() * (1.5 if key == "P" else 2.9)))
def load(W, name, key, variant):
    """corners in boxes for one run, which squares are blank, and the grid"""
    z = np.load(W / f"{name}.npz"); X = z[key].astype(float); D = 7 if name == "locus" else 6; blank = np.isnan(X).any((1, 2)); T = len(X)
    if variant == "hidden": one, run = hide(T); blank = blank | one | run
    f = W / f"cube-{name}-{key}-{'hidden' if variant == 'hidden' else 'all'}.npy"
    if not f.exists(): p, b, _ = cube(X, blank, D); np.save(f, p); print(f"cube of {name} {key} {variant}: {p.round(3).tolist()}, fit {b:.4f}", flush=True)
    u = place(X, np.load(f), D); o = np.arange(T)
    if variant == "shuffled": o = np.random.default_rng(9).permutation(T)
    if variant == "shuffled64": o = np.lexsort((np.random.default_rng(9).random(T), o // 64))
    return u[o], blank[o], D
if __name__ == "__main__":
    W = pathlib.Path(sys.argv[1]); name, key = sys.argv[2:4]; variant = sys.argv[6] if len(sys.argv) > 6 else "all"; (W / "runs").mkdir(exist_ok=True); u, blank, D = load(W, name, key, variant); g = Grid(D); st = dict(SET, **errors(np.load(W / f'{name}.npz'), key)); print({k: round(v, 4) for k, v in st.items()}, flush=True)
    for s in range(int(sys.argv[4]), int(sys.argv[5]) + 1):
        f = W / "runs" / f"{name}-{key}-{variant}-{s}.npz"
        if f.exists(): continue
        try: own, wd, ins = solve(g, u, blank, s, st, say=lambda *a: print(*a, flush=True))
        except SystemExit as e: print(f"  start {s}: {e}; it counts as a start in which nothing is placed", flush=True); own, wd, ins = np.full(len(u), -1), np.zeros(len(u), int), np.zeros(g.M, bool)
        np.savez_compressed(f, own=own.astype(np.int32), wd=wd.astype(np.int8), inside=np.packbits(ins))
