"""Settings from P1 and P2 only: error of the list, score, limits, drift of the numbers.  PYTHON -B practice.py WORK > practice.txt"""
from colors import *; W = sys.argv[1]; C = {k: Calc(W, k) for k in ("P1", "P2")}; best = None
for f in (0, .25, .5, .75, 1):
    m, _ = listed(W, "P1", f); r, sh = decide.pairs(C["P1"], m); q = (r >= 0).mean(); print("added error of the list, factor %.2f: %.4f of the squares paired (FEND 0.417)" % (f, q), flush=True)
    if best is None or abs(q - .417) < best[0]: best = (abs(q - .417), f, r)
f = best[1]; r = best[2]; print("taken:", f); H, T = [[] for _ in SCORES], []
for k in C:
    m, Z = listed(W, k, f); t = decide.truth(C[k], Z) >= .5; p = pieces(C[k]); T.append(t[p]); print(k, "pieces of 20 squares or more", p.sum(), "present", t[p].sum()); [H[j].append((n[p], h[p])) for j, (n, h) in enumerate(scores(C[k], m))]
    if k == "P1": t1 = decide.truth(C[k], Z)
T = np.concatenate(T); G = np.round(np.arange(0, 1.02, .02), 2); top = None
for j, s in enumerate(SCORES):
    n, h = (np.concatenate(x) for x in zip(*H[j])); ok = max((((answer(n, h, l, l) == T).sum(), -abs(l - .5), l) for l in G)); print("score", s, "| best single limit %.2f: %d right of %d, with 5 own squares %d | middle values present %.2f absent %.2f" % (ok[2], ok[0], len(T), (n >= 5).sum(), np.median(h[(n >= 5) & T]), np.median(h[(n >= 5) & ~T])))
    if top is None or ok[0] > top[0]: top = (ok[0], j, n, h)
_, j, n, h = top; L = []
for lo in G:
    for hi in G[G >= lo]: a = answer(n, h, lo, hi); d = a >= 0; L.append((d.mean(), (a == T)[d].mean() if d.any() else 0, lo, hi))
A = [l for l in L if l[1] >= .93]; A = max(A, key=lambda l: (l[0], l[1])) if A else None
if A is None or A[0] < .85: A = max([l for l in L if l[0] >= .85] or L, key=lambda l: (l[1], l[0])); print("no pair of limits decides 85% with 93% right")
print("taken: score", SCORES[j], "limits %.2f and %.2f | decided %.3f, right %.3f" % (A[2], A[3], A[0], A[1])); D, M, X, _ = decide.groups(C["P1"], r); y = D - X @ t1; V = []
for v in (.3, 1, 3, 10, 30):
    for a in (.3, 1, 3, 10): g = np.linalg.cholesky(v * np.minimum(M[:, None], M[None]) + a * np.eye(len(y)) + .01**2 * np.outer(M, M)); z = np.linalg.solve(g, y); V.append((-np.log(np.diag(g)).sum() - .5 * z @ z, v, a))
_, v, a = max(V); print("numbers, drift: variance for a main square %g, of a group %g" % (v, a)); np.savez(f"{W}/settings.npz", factor=f, score=j, lo=A[2], hi=A[3], v=v, a=a)
