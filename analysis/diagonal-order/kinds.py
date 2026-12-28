"""Fourth addition: which made kind of list is DIAGONAL like?   kinds.py"""
import sys, numpy as np; from data import *
K = ["cache", "tipsify", "strips", "spread", "walk", "rings2", "ico", "decimate", "remesh2", "remesh", "metaball", "cubes"]; r = np.random.default_rng(1)
def describe(T):
    P = T.mean(1); n = len(P); rd = np.median(L(P[r.integers(0, n, 40000)] - P[r.integers(0, n, 40000)])); a = [np.log(np.median(L(P[k:] - P[:-k])) / rd) for k in (1, 2, 4, 8, 16, 32, 64, 128)]
    s = np.stack([L(T[:, i] - T[:, (i + 1) % 3]) for i in range(3)], 1).min(1) > 1; b = []
    for k in range(1, 31): g = s[k:] & s[:-k]; b.append(np.sqrt((L(T[:-k][g][:, :, None] - T[k:][g][:, None]) <= 1).any((1, 2)).mean()))
    return np.array(a), np.array(b)
A = {k: describe(load("v-" + k)) for k in K}; B = {k: describe(load("v-" + k + "-b")) for k in K}; sa, sb = [np.sqrt(np.mean(np.var([x[i] for x in list(A.values()) + list(B.values())], 0))) for i in (0, 1)]
dist = lambda x, y: float(np.sqrt((((x[0] - y[0]) / sa) ** 2).mean() / 2 + (((x[1] - y[1]) / sb) ** 2).mean() / 2)); ok = 0
print("naming: each list of one body, its nearest of the other")
for X, Y, nm in ((A, B, "first"), (B, A, "second")):
    for k in K: d = {q: dist(X[k], Y[q]) for q in K}; o = sorted(d, key=d.get); ok += o[0] == k; print(f"   {nm} body {k:9s} nearest {o[0]:9s} {d[o[0]]:.2f}, then {o[1]:9s} {d[o[1]]:.2f}; same kind {d[k]:.2f}")
print(f"right {ok} of {2*len(K)}"); T = load("diagonal")
for nm, X in (("DIAGONAL", T), ("  first half", T[:7350]), ("  second half", T[7350:]), ("  first tenth of threes left out", T[1470:]), ("  runs of 16 shuffled", runs(T, 16, r)), ("  read backwards", T[::-1])):
    x = describe(X)
    for Y, b in ((A, "first body"), (B, "second body")): d = {q: dist(x, Y[q]) for q in K}; o = sorted(d, key=d.get)[:4]; print(f"{nm}, against {b}: " + ", ".join(f"{q} {d[q]:.2f}" for q in o))
np.set_printoptions(precision=2, suppress=True, linewidth=220); x = describe(T); print("log D and corners again (root), DIAGONAL", x[0], x[1]); [print(f"  {k}", A[k][0], A[k][1]) for k in K]
