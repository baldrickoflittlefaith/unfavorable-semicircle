"""Test 12 of CHECKS.txt.   WORK=... PYTHON -B analysis/diagonal-mesh/passes.py"""
import os, sys, numpy as np; from bisect import bisect_left; sys.path.insert(0, "analysis/diagonal-mesh"); from partners import pairs; W = os.environ["WORK"]; SEEN = [129, 338, 1145, 1147, 1392, 1394, 1629, 2286, 2594, 2596]
def chain(p, q):
    o = np.lexsort((-q, p)); t = []; pos = []; prev = [-1] * len(o); idx = []
    for n, k in enumerate(o):
        z = bisect_left(t, q[k]); prev[n] = idx[z - 1] if z else -1
        if z == len(t): t.append(q[k]); idx.append(n)
        else: t[z] = q[k]; idx[z] = n
    r = []; n = idx[-1] if idx else -1
    while n >= 0: r.append(o[n]); n = prev[n]
    return np.array(r[::-1])
def run(n):
    X = np.load(f"{W}/yuv-{n}.npy").reshape(-1, 3, 3); _, g, i, l, ((x, y), (u, v)) = pairs(X); r = np.random.default_rng(1); print("\n" + n); out = {}
    for nm, a, b in (("opposite", g[x], g[y]), ("same way", g[u], g[v])):
        k = b - a > 60
        if n == "diagonal": k &= ~np.isin(a, SEEN)
        p = np.unique(np.stack([a[k], b[k]], 1), axis=0); c = chain(p[:, 0], p[:, 1]); z = max(len(chain(p[:, 0], r.permutation(p[:, 1]))) for _ in range(200)); print(f"  a. {nm}: {len(p)} far pairs, longest rising chain {len(c)} = {len(c)/len(p):.2f}; dealt out anew, best of 200: {z}"); out[nm] = (p, c)
    return out
for n in ("v-T", "v-I", "diagonal"): R = run(n)
p, c = R["opposite"]; q = p[c]; print("  chain, every 8th:", q[::8].tolist())
o, e = p[::2], p[1::2]
def near(o, e): m = np.array([np.median(o[np.argsort(np.abs(o[:, 0] - s))[:15], 1]) for s in e[:, 0]]); return (np.abs(m - e[:, 1]) <= 100).mean(), (np.abs(m - e[:, 1]) <= 300).mean()
r = np.random.default_rng(2); z = [near(np.c_[o[:, 0], r.permutation(o[:, 1])], np.c_[e[:, 0], r.permutation(e[:, 1])]) for _ in range(20)]; print("  b. even ones within 100 and 300 places of the curve of the odd ones", near(o, e), "; dealt out anew, best", np.max(z, 0))
a = q[:25]; b = q[-25:]; f = np.polyfit(a[:, 0], a[:, 1], 1); h = np.polyfit(b[:, 0], b[:, 1], 1); print("  c. slope at the start", f[0].round(2), "F there", f[1].round(), "| slope at the end", h[0].round(2), "group 14,700 reached at s =", ((14700 - h[1]) / h[0]).round(), "| lowest s'", q[0], "highest s", q[-1])
np.save(f"{W}/chain.npy", q)
