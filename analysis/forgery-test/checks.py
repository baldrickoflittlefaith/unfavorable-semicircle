"""The checks of CHECKS.txt section 2.  X: H x W x 3, phase: H x W whole numbers (pixel number mod period), U: the phases no video shows."""
import numpy as np
from scipy import stats
from scipy.ndimage import uniform_filter
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score
cor = lambda a, b: np.corrcoef(a, b)[0, 1] if len(a) > 5 and a.std() > 0 and b.std() > 0 else np.nan
def blur5(g, k):  # as in lock_missing.py: mean of the known pixels in the 5 x 5 around, without the middle
    k = k.astype(float); v = np.where(k > 0, g, 0.); return (uniform_filter(v, 5, mode="wrap") * 25 - v) / np.maximum(uniform_filter(k, 5, mode="wrap") * 25 - k, 1)
def table(X, phase, U, lit=40):
    X = X.astype(float); g = X.mean(2); n = phase.max() + 1; S = [p for p in range(n) if p not in U]; shown = ~np.isin(phase, U); L = np.roll(X, 1, 1); R = np.roll(X, -1, 1); inn = np.zeros(g.shape, bool); inn[:, 1:-1] = 1
    near = np.minimum(abs(X - L).max(2), abs(X - R).max(2)); mid = abs(X - (L + R) / 2).max(2); w = X.max(2) - X.min(2); E, A = blur5(g, shown), blur5(g, np.ones(g.shape, bool)); rg = X[..., 0] - X[..., 1]; Rg = np.roll(rg, -1, 1); lt = g > lit
    bins = np.array([1, 4, 10, 20, 40, 80, 140]); H = np.digitize(g, bins); both = lt & (np.roll(g, -1, 1) > lit) & inn
    f = {"a share lit": lambda m: lt[m].mean(), "b fit with shown pixels around": lambda m: cor(g[m], E[m]), "c lit copies of a neighbour": lambda m: (near[m & lt & inn] <= 8).mean(), "d lit, mean of both": lambda m: (mid[m & lt & inn] <= 8).mean(),
         "e median difference": lambda m: np.median(near[m & lt & inn]), "f colour spread": lambda m: w[m & lt].mean(), "g grain (spread)": lambda m: g[m].std(), "h fit with all around": lambda m: cor(g[m], A[m]), "j colour like next pixel": lambda m: cor(rg[m & both], Rg[m & both])}
    def test(fn):
        v = np.array([fn(phase == p) for p in range(n)]); a, b = v[U], v[S]; sd = b.std(ddof=1)
        if not sd > 0: return b.mean(), a.mean(), 1. if a.mean() == b.mean() else 0.
        t = (a.mean() - b.mean()) / (sd * np.sqrt(1 / len(a) + 1 / len(b))); return b.mean(), a.mean(), 2 * stats.t.sf(abs(t), len(b) - 1)
    r = {k: test(fn) for k, fn in f.items()}; h = [test(lambda m, q=q: (H[m] == q).mean()) for q in range(8)]; z = min(h, key=lambda x: x[2]); r["i brightness histogram"] = (z[0], z[1], min(1, 8 * z[2]))
    res = g - E; un = ~shown; pu = []
    for dy, dx in ((1, 1), (1, 0), (2, -1), (2, 1), (1, -1)):
        a, b = res[:-dy, 2:-2], res[dy:, 2 + dx: res.shape[1] - 2 + dx]; ua, ub = un[:-dy, 2:-2], un[dy:, 2 + dx: un.shape[1] - 2 + dx]; q = ua & ub
        if q.sum() > 200: s = ~ua & ~ub; c1, c0 = cor(a[q], b[q]), cor(a[s], b[s]); pu.append((dy, dx, int(q.sum()), c1, c0, (np.arctanh(c1) - np.arctanh(c0)) / np.sqrt(1 / (q.sum() - 3) + 1 / (s.sum() - 3)) if np.isfinite(c1) else np.inf))
    z = sum(p[5] for p in pu) / max(1, len(pu)) ** .5; r["k links between unseen pixels"] = (np.mean([p[4] for p in pu]), np.mean([p[3] for p in pu]), float(2 * stats.norm.sf(abs(z)))) if pu else (np.nan, np.nan, 1.)
    return r, pu
def learned(X, phase, U, controls=True, cut=15, most=None):
    X = X.astype(np.float32); g = X.mean(2); n = phase.max() + 1; f = [X[..., c] for c in range(3)]; df = []
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            if dy or dx: q = np.roll(X, (-dy, -dx), (0, 1)); f += [q[..., c] for c in range(3)]; df.append(np.abs(q - X).max(2))
    m = blur5(g, np.ones(g.shape, bool)); F = np.stack(f + df + [m, g - m, np.min(df, 0)], -1); ok = m > cut; B = np.mgrid[:g.shape[0], :g.shape[1]][0] // 25 % 5
    def auc(lab, use):
        p = np.zeros(g.shape)
        for k in range(5):
            tr, te = use & (B != k), use & (B == k); p[te] = HistGradientBoostingClassifier(max_iter=120, learning_rate=.06, max_leaf_nodes=15, min_samples_leaf=60, l2_regularization=5, class_weight="balanced", early_stopping=False, random_state=0).fit(F[tr], lab[tr]).predict_proba(F[te])[:, 1]
        return roc_auc_score(lab[use], p[use])
    un = np.isin(phase, U); a = auc(un, ok); c = []
    for s in range(1, n if controls else 1):
        V = (np.array(U) + s) % n
        if not set(V) & set(U): c.append(auc(np.isin(phase, V), ok & ~un))
        if most and len(c) >= most: break
    return a, c
