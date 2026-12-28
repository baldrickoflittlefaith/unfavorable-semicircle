"""control.py : how often is the right text of 1 to 6 characters found first? CHECKS.txt, step 2b and 2c. Usage as grid.py, with DECODE = the compiled decode.c:  python -B control.py control|loop"""
from texts import *; import ctypes
lib_ = ctypes.CDLL(os.environ["DECODE"]); AL = np.array([10, 13, *range(32, 127)], np.int32); DP = ctypes.POINTER(ctypes.c_double); IP = ctypes.POINTER(ctypes.c_int)
def decode(H, v, radius, K, limit=200000):
    n = len(v); U = np.ascontiguousarray(np.linalg.cholesky(H).T); cen = np.ascontiguousarray(v + 128.); bo = np.zeros(K); oo = np.zeros((K, n), np.int32); f = lib_.decode; f.restype = ctypes.c_int
    k = f(n, U.ctypes.data_as(DP), cen.ctypes.data_as(DP), ctypes.c_double(radius), K, AL.ctypes.data_as(IP), len(AL), ctypes.c_long(limit), bo.ctypes.data_as(DP), oo.ctypes.data_as(IP)); cutoff = k < 0; k = -k - 1 if cutoff else k; return bo[:k], oo[:k], cutoff
def key(v):
    v = tuple(int(x) for x in v); n = len(v)
    for p in range(1, n + 1):
        if n % p == 0 and v == v[:p] * (n // p): v = v[:p]; break
    return min(v[i:] + v[:i] for i in range(len(v)))
def fine(cp, n):
    """places in steps of 0.01 character, stacked: places x 126 x n, and the forms of the three sets of turns"""
    if n not in cp.__dict__.setdefault("E", {}):
        cp.prepare(n, .01); D = cp.D[n]; cp.E[n] = (np.stack([d[2] for d in D]), [np.stack([d[3][q] for d in D]) for q in (0, 1, 2)])
        if n > 4: cp.D[n] = [d for i, d in enumerate(D) if (i // 4) % 5 == 0]
    return cp.E[n]
def cost(cp, n, st, w):
    W, H = fine(cp, n); g = W @ w; return np.stack([st[q][1] - 2 * g @ st[q][0] + np.einsum("i,gij,j->g", w, H[q], w) for q in (0, 1, 2)], 1)
def search(cp, n, st, K=30):
    """the K best texts of n characters over all t0 and N: dict key -> (cost, text)"""
    G = []
    for i, (t0, N, W, H) in enumerate(cp.D[n]): r = W.T @ st[2][0]; h = H[2] + 1e-6 * np.eye(n); v = np.linalg.solve(h, r); G.append((st[2][1] - v @ r, i, h, v))
    G.sort(key=lambda g: g[0]); pool = {}; rad = np.inf
    for m, i, h, v in G:
        if m >= rad: break
        bo, oo, _ = decode(h, v, min(rad - m, 1e12), K)
        for b, o in zip(bo, oo):
            k = key(o)
            if k not in pool or pool[k][0] > m + b: pool[k] = (m + b, o.copy())
        if len(pool) >= K: rad = sorted(p[0] for p in pool.values())[K - 1]
    return dict(sorted(pool.items(), key=lambda p: p[1][0])[:K])
def score(cp, n, st, text):
    """each half of the turns fits t0 and N, the other half scores"""
    c = cost(cp, n, st, np.array(text, float) - 128); return c[c[:, 0].argmin(), 1] + c[c[:, 1].argmin(), 0]
WORDS = ["GREET", "stabilitory", "hold", "testing", "no_results", "...stabilitory...hold", "...testing...", "...no_results"]
show = lambda v: "".join(chr(x) if 32 <= x < 127 else {10: "\\n", 13: "\\r"}[x] for x in v)
if __name__ == "__main__":
    cp = Copy((0, "rar")); rng = np.random.default_rng(25)
    for n in range(1, 7): fine(cp, n)
    LE = leftovers(cp, 60, rng); sig = np.sqrt((LE ** 2).mean()); print("CLEAN 0 rar; noise from 60 stretches of known text %.3f (from %.2f to %.2f)" % (sig, LE.std(1).min(), LE.std(1).max()), flush=True); ll = 120 / (2 * sig ** 2 * len(cp.t))
    if sys.argv[1] == "control":
        for kind in ("known words", "random texts"):
            for n in range(1, 7):
                if kind == "known words": P = sorted({w[i:i + n] for w in WORDS for i in range(len(w) - n + 1)}); P = [p for p in P if len(key([ord(x) for x in p])) == n or n == 1]; T = [[ord(x) for x in p] for p in P]; T = (T * 40)[:max(40, len(T))]
                else: T = rng.choice(AL, (40, n)).tolist()
                given = opened = 0; mis = []; rank = []; near = []
                for tx in T:
                    v = np.array(tx, float) - 128; t0 = rng.uniform(-.5, .5) * W0 / n; N = int(round((cp.b - t0) * n / W0)) - int(rng.integers(0, 2)); z = cp.B @ (cp.loopmat(n, t0, N) @ v) + LE[rng.integers(len(LE))]; st = cp.stats(z); me = score(cp, n, st, tx); full = cost(cp, n, st, v)[:, 2].min(); mis.append(np.sqrt(full / len(cp.t))); k0 = key(tx); ok = {}
                    for m in range(1, 7): p = search(cp, m, st); s = [score(cp, m, st, q[1]) for k, q in p.items() if k != k0]; ok[m] = min(s, default=np.inf); 
                    if n in ok: given += me < ok[n]; opened += me < min(ok.values())
                    q = search(cp, n, st); near.append(sum((c[0] - min(full, *[x[0] for x in q.values()])) * ll < 3 for c in q.values()))
                print("  %-12s %d characters, %d loops: right text first %.0f%% with the length given, %.0f%% with it open; misfit of the right text %.2f (median), %.2f (highest); texts within 3 of the best: median %s" % (kind, n, len(T), 100 * given / len(T), 100 * opened / len(T), np.median(mis), max(mis), "30 or more" if np.median(near) >= 30 else "%d" % np.median(near)), flush=True)
    else:
        for c in ((0, "rar"), (1, "rar")):
            q = Copy(c); st = q.stats(q.z); print("CLEAN %d %s" % c)
            for n in range(1, 7):
                fine(q, n); p = search(q, n, st, 60); s = sorted((score(q, n, st, t), show(t), np.sqrt(m / len(q.t))) for m, t in p.values()); print("  %d characters, best by the halves (misfit of the whole; log-likelihood under the first):" % n, "  ".join("[%s] %.2f %.1f" % (t, m, (a - s[0][0]) * ll) for a, t, m in s[:12]), "| within 3: %d%s" % (sum((a - s[0][0]) * ll < 3 for a, _, _ in s), " (list of 60 full)" if len(s) >= 60 else ""), flush=True)
