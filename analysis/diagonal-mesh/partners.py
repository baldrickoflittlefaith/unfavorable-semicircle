"""Tests 7 and 8 of CHECKS.txt.   WORK=... nice PYTHON -B analysis/diagonal-mesh/partners.py [NAME...]"""
import os, sys, numpy as np; from scipy.spatial import cKDTree; W = os.environ["WORK"]; np.set_printoptions(precision=2, suppress=True, linewidth=220)
T4 = np.array([.6, 2.2, 2.2]); CL = [2.5, 3.5, 5, 7, 12]
def pairs(X, least=2.5, tol=T4):
    """-> usable sides (group, place, length), and the meetings (side, side, opposite?)"""
    Z = X / tol; d = np.stack([np.abs(Z[:, i] - Z[:, (i + 1) % 3]).max(1) for i in range(3)], 1); good = d.min(1) > 1; g, i = np.nonzero(good[:, None] & (d >= least)); a, b = Z[g, i], Z[g, (i + 1) % 3]; t = cKDTree(np.hstack([a, b])); out = []
    for o, q in ((True, np.hstack([b, a])), (False, np.hstack([a, b]))):
        h = t.query_ball_point(q, 1., p=np.inf); x = np.repeat(np.arange(len(h)), [len(y) for y in h]); y = np.array([z for l in h for z in l], int); k = (g[x] < g[y]); out.append((x[k], y[k]))
    return good.sum(), g, i, d[g, i], out
def run(n, X):
    m, g, i, l, ((xo, yo), (xs, ys)) = pairs(X); N = len(g); c = np.digitize(l, CL) - 1
    e = np.zeros(N); np.add.at(e, xo, 1); np.add.at(e, yo, 1); np.subtract.at(e, xs, 1); np.subtract.at(e, ys, 1); r = np.random.default_rng(0); bl = g // 100; nb = bl.max() + 1
    def boot(mask): s = np.bincount(bl[mask], e[mask], nb); w = np.bincount(bl[mask], minlength=nb); k = r.integers(0, nb, (400, nb)); return np.percentile(s[k].sum(1) / np.maximum(w[k].sum(1), 1), [2.5, 97.5])
    print(f"\n{n}: {m} groups with three different corners, {N} sides; opposite {len(xo)}, same way {len(xs)}"); al = np.ones(N, bool)
    print("   7. opposite less same way, for each side:", round(e.mean(), 3), "limits", boot(al), "| at AB BC CA", np.array([e[i == j].mean() for j in range(3)]), "limits", [boot(i == j).round(2).tolist() for j in range(3)], "\n      by length", [(f"{CL[j]}+", int((c == j).sum()), round(e[c == j].mean(), 2) if (c == j).any() else None) for j in range(len(CL))])
    lag = lambda x, y: g[y] - g[x]; near = lag(xo, yo) <= 60; ns = lag(xs, ys) <= 60; print("      of these within 60 places:", int(near.sum()), "opposite,", int(ns.sum()), "same way; lags 1 to 12, opposite", np.bincount(lag(xo, yo), minlength=13)[1:13], "same", np.bincount(lag(xs, ys), minlength=13)[1:13])
    O = np.zeros((3, 3), int); S = O.copy(); np.add.at(O, (i[xo[near]], i[yo[near]]), 1); np.add.at(S, (i[xs[ns]], i[ys[ns]]), 1); print("   8. table within 60, opposite", O.tolist(), "same way", S.tolist(), "less", (O - S).tolist(), flush=True); return e.mean()
if __name__ == "__main__":
    for n in ("QA", "QB", "QC", "T", "I"):
        if os.path.exists(f"{W}/yuv-v-{n}.npy"): run("OURS " + n, np.load(f"{W}/yuv-v-{n}.npy").reshape(-1, 3, 3))
    F = np.load(f"{W}/yuv-diagonal.npy"); X = F.reshape(-1, 3, 3); run("DIAGONAL", X); run("  first half", X[:7350]); run("  second half", X[7350:]); run("  from frame 1", F[1:-2].reshape(-1, 3, 3)); run("  from frame 2", F[2:-1].reshape(-1, 3, 3)); r = np.random.default_rng(3); Y = X.copy(); h = r.random(len(X)) < .5; Y[h] = X[h][:, ::-1]; run("  half of the groups turned round", Y)
