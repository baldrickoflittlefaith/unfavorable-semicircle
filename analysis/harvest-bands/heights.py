"""Q3 of CHECKS.txt. PYTHON -B analysis/harvest-bands/heights.py"""
import sys; sys.path.insert(0, "analysis/harvest-bands")
import numpy as np; from squares import squares; from scipy.spatial import cKDTree
S = squares(); r, n, X, z = S[:, 0].astype(int), S[:, 1].astype(int), S[:, 2:4], S[:, 4]; rng = np.random.default_rng(1)
two = (r > 45) | ((r == 45) & (n >= 70)); print("row 675 jumps to the second group at square", np.flatnonzero(np.abs(np.diff(X[r == 45], axis=0)).max(1) > 10)[:5], "of 116")
res = []; me = []
for k in range(70):
    s = r == k; m = n[s] // 10; P = np.array([np.r_[X[s][m == i].mean(0), z[s][m == i].mean()] for i in range(m.max() + 1) if (m == i).sum() == 10]); A = np.c_[P[:, :2], np.ones(len(P))]
    f = np.linalg.lstsq(A, P[:, 2], rcond=None)[0]; e = P[:, 2] - A @ f; res += list(e * np.sqrt(len(P) / (len(P) - 3))); me.append(e.std() / np.sqrt(len(P) - 3))
err = np.std(res); print("PRECISION: error of a 60-pixel piece at most %.2f levels, of a row's mean at most %.2f" % (err, np.median(me)))
for nm, k in (("first group", ~two), ("second group", two)):
    R = [z[k & (r == i)].mean() for i in np.unique(r[k])]; print("%s: %d squares, red %.0f to %.0f, green %.0f to %.0f (1%% to 99%%: %s); mean blue of the rows %.2f to %.2f, spread %.2f" % (nm, k.sum(), X[k, 0].min(), X[k, 0].max(), X[k, 1].min(), X[k, 1].max(), np.percentile(X[k], [1, 99], axis=0).round(1).tolist(), min(R), max(R), np.std(R)))
a, b = np.flatnonzero(~two), np.flatnonzero(two); hit = cKDTree(X[a]).query_ball_point(X[b], 3); pair = {}
for j, h in zip(b, hit):
    for i in h: pair.setdefault((r[i], r[j]), []).append((z[i], z[j]))
Q = np.array([(i, j, *np.mean(v, 0), len(v)) for (i, j), v in pair.items() if len(v) >= 30]); d = Q[:, 3] - Q[:, 2]
print("TWO SHEETS: %.0f%% of the second group's squares have one of the first within 3 levels; %d pairs of rows meet; second minus first: middle %.2f, lowest %.2f, highest %.2f, above 0 in %.0f%%" % (100 * np.mean([len(h) > 0 for h in hit]), len(Q), np.median(d), d.min(), d.max(), 100 * (d > 0).mean()))
c = np.corrcoef(Q[:, 2], Q[:, 3])[0, 1]; js = np.unique(Q[:, 1]); mj = {j: Q[Q[:, 1] == j, 3].mean() for j in js}; ctl = []
for _ in range(1000): q = dict(zip(js, rng.permutation([mj[j] for j in js]))); ctl.append(np.corrcoef(Q[:, 2], [q[j] for j in Q[:, 1]])[0, 1])
print("PARALLEL: correlation %.2f; 99%% of the exchanges under %.2f" % (c, np.percentile(ctl, 99))); print("   pairs (row, row, blue below, blue above):", [(int(i) + 630, int(j) + 630, round(u, 1), round(v, 1)) for i, j, u, v, _ in Q])
for nm, k in (("first", ~two), ("second", two)):
    g = r[k]; M = np.array([np.r_[X[k][g == i].mean(0), z[k][g == i].mean()] for i in np.unique(g)]); A = np.c_[M[:, :2], np.ones(len(M))]; f = np.linalg.lstsq(A, M[:, 2], rcond=None)[0]; e = M[:, 2] - A @ f
    print("%s group, plane through the row means: %.4f a level of red, %.4f of green; spread of the rows %.2f, about the plane %.2f" % (nm, f[0], f[1], M[:, 2].std(), e.std()))
