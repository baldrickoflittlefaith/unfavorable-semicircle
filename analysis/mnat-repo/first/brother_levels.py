"""Which sets of colour levels can the bars of BROTHER hold, and does its green (number 8) form a picture by itself?  Bars only.
A number is at least as high as every bar that it could hold down; if it is the only one that can hold a bar down, it is exact.
Predictions: levels that are right leave no impossible pixel; a picture makes neighbours alike, filler numbers do not.   python3 -I brother_levels.py PROJECT"""
import sys, numpy as np
sys.path.insert(0, sys.argv[1] + "/analysis/sn-bars"); from window import bounds, RULE
a = np.fromfile(sys.argv[1] + "/viewer/composites/columns/brother.col", np.uint8).reshape(50, -1).astype(int); L = bounds(a, RULE); n = a.shape[1]; hi = np.full((51, n), 38)
for k, w in enumerate(RULE, 2):
    hit = L[w] <= a[k - 1]; one = hit.sum(0) == 1
    for j, i in enumerate(w): m = hit[j] & one; hi[i][m] = np.minimum(hi[i][m], a[k - 1][m])
def ok(levels): return np.all([np.any([(L[i] <= v) & (v <= hi[i]) for v in levels], 0) for i in (3, 8, 19)], 0)
grey = ok([29])
for nm, sets in (("0 and 255", [[0, 38]]), ("the 16 Windows colours", [[0, 19], [0, 38], [29]]), ("0, 128, 255", [[0, 19, 38]]), ("0, 128, 255 and grey 192", [[0, 19, 38], [29]])): print(f"levels {nm}: {n - np.any([ok(s) for s in sets], 0).sum()} of {n} pixels impossible")
rng = np.random.default_rng(0)
def like(i):                                      # number i, only pixels that are surely 19 or less (-1) or surely above (+1); centred within pixels of the same red height and the same blue=0 answer
    v = np.where(hi[i] <= 19, -1., np.where(L[i] > 19, 1., 0)); v[L[3] == 29] = 0; c = L[3] * 2 + (hi[19] == 0); s = v != 0; g = [np.where(s & (c == k))[0] for k in np.unique(c[s])]
    def score(v):
        w = v.copy()
        for q in g: w[q] -= w[q].mean()
        w = w.reshape(100, 100); return sum((w[d:] * w[:-d]).sum() / d ** 2 for d in (1, 2, 3))      # only the pixels straight above, never the same row
    r = []
    for _ in range(1000):
        t = v.copy()
        for q in g: t[q] = v[rng.permutation(q)]
        r.append(score(t))
    return s.sum(), (score(v) - np.mean(r)) / np.std(r), (max(r) - np.mean(r)) / np.std(r)
for i in (8, 9, 10, 11, 12, 13, 14): print("number", i, "decided in %d pixels; likeness of upright neighbours %.1f standard errors, best of 1,000 shuffles %.1f" % like(i))
