"""Settings from the practice case: added noise (share of pairs as in FEND), drift, limit of the colors.  PYTHON -B practice.py WORK > practice.txt; writes WORK/settings.npz"""
from decide import *; W = sys.argv[1]; C = Calc(W, "practice"); Z = np.load(f"{W}/practice-sent.npz"); c = Z["c"][CH:].astype(float); rng = np.random.default_rng(0); e = rng.normal(0, 1, c.shape); best = None
print("practice: squares calculated", len(C.X), "kept", C.kept.sum(), "| pieces in the five boxes", C.n5, "with 20 squares or more", (C.size[:C.n5] >= 20).sum())
for s in (0, .5, 1):
    m = (c + s * e).reshape(-1, 3, 3).mean(1); r, sh = pairs(C, m); q = (r >= 0).mean(); print("  added noise %.1f levels: %.4f of the squares paired, shift %s" % (s, q, sh), flush=True)
    if best is None or abs(q - .417) < best[0]: best = (abs(q - .417), s, m, r)
_, s, m, r = best; print("chosen:", s); D, M, A, raw = groups(C, r); t = truth(C, Z); y = D - A @ t; near = cKDTree(Z["X"][Z["ix"]]); true = np.arange(len(m)); err = []
print("groups", len(D), "| spread of D inside a group (middle half) %.1f squares" % np.median(np.percentile(raw, 75, 1) - np.percentile(raw, 25, 1)), "| surplus at the end %.0f, of it from the pieces %.0f" % (D[-1], (A @ t)[-1]))
L = []
for v in (.3, 1, 3, 10, 30):
    for a in (.3, 1, 3, 10):
        K = v * np.minimum(M[:, None], M[None]) + a * np.eye(len(y)) + .01**2 * np.outer(M, M); G = np.linalg.cholesky(K); z = np.linalg.solve(G, y); L.append((-np.log(np.diag(G)).sum() - .5 * z @ z, v, a))
L.sort(reverse=True); print("drift, best five (score, variance for a main square, variance of a group):", [tuple(np.round(l, 3)) for l in L[:5]]); _, v, a = L[0]
x, se, free, _, sl = numbers(D, M, A, v, a); p = np.arange(C.n) < C.n5; T = t >= .5; print("numbers: slope %.4f" % sl)
def tell(w, ok, lab): print("  %-46s %d pieces, right %.3f" % (lab, w.sum(), ok[w].mean() if w.any() else 0))
ok = (x > .5) == T
for lo in (5, 10, 20, 50, 100): tell(p & (C.size >= lo), ok, "%d squares or more" % lo)
tell(p & (free < 1), ok, "larger than the usual miss"); tell(p & (abs(x - .5) > 1.64 * se), ok, "sure")
n, h = share(C, m); w = p & (n >= 5); lim = max(np.arange(.05, 1, .01), key=lambda l: (((h[w] > l) == T[w]).mean(), -abs(l - .5))); print("colors: pieces with 5 squares of their own", w.sum(), "| share found, present: %.2f, absent: %.2f (middle values) | limit %.2f, right %.3f" % (np.median(h[w & T]), np.median(h[w & ~T]), lim, ((h[w] > lim) == T[w]).mean()))
np.savez(f"{W}/settings.npz", noise=s, v=v, a=a, limit=lim)
