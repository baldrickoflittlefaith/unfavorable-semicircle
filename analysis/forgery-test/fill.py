"""Fill dropped pixels from the shown ones only.  Used by lock.py, clean.py and brill.py.
known: H x W, True where the forger has the colour.  X: H x W x 3, anything where not known."""
import numpy as np
from scipy.ndimage import gaussian_filter
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.neighbors import NearestNeighbors
def delta(s): n = 2 * int(4 * s + 2) + 1; d = np.zeros((n, n)); d[n // 2, n // 2] = 1; return d
def around(v, k, s):            # weighted mean of the known pixels around each pixel, never the pixel itself
    k = k.astype(float); v = np.where(k > 0, v, 0.); w0 = gaussian_filter(delta(s), s, truncate=4).max(); G = lambda a: gaussian_filter(a, s, truncate=4, mode="constant")
    return (G(v) - w0 * v) / np.maximum(G(k) - w0 * k, 1e-6)
def shift(a, dy, dx):
    return np.roll(a, (-dy, -dx), (0, 1))
def features(X, known):
    X = X.astype(float); g = np.where(known, X.mean(2), np.nan); g0 = np.nan_to_num(g); f = [around(g0, known, s) for s in (.6, 1, 1.5, 2.5, 5, 10)]
    f += [around(X[..., c], known, s) for c in range(3) for s in (1, 2.5)]; m = around(g0, known, 1.5)
    f += [np.sqrt(np.maximum(around((g0 - m) ** 2, known, s), 0)) for s in (1.5, 4)]
    f += [shift(g, dy, dx) for dy in range(-2, 3) for dx in range(-2, 3) if dy or dx]
    y, x = np.mgrid[:X.shape[0], :X.shape[1]]; return np.stack(f + [y, x], -1).astype(np.float32)
def fills(X, known, seeds=(1,), trees=250):
    H, W, _ = X.shape; X = X.astype(float); out = {}; gone = ~known; F = features(X, known); a = F[gone]; b = F[known]; V = X[known]; rng0 = np.random.default_rng(0)
    r = X.reshape(-1, 3); k = known.ravel(); i = np.flatnonzero(~k); ks = np.flatnonzero(k); p = np.searchsorted(ks, i); lo, hi = ks[np.maximum(p - 1, 0)], ks[np.minimum(p, len(ks) - 1)]
    q = r.copy(); q[i] = r[np.where(np.abs(i - lo) <= np.abs(hi - i), lo, hi)]; out["N nearest"] = q.reshape(H, W, 3)
    q = X.copy(); q[gone] = np.stack([around(X[..., c], known, 1)[gone] for c in range(3)], -1); out["I blend"] = np.rint(np.clip(q, 0, 255))
    y, x = np.nonzero(gone); yk, xk = np.nonzero(known)          # grain copy: surroundings = blur at two scales, spread, hue, place
    root = lambda v: np.sqrt(np.maximum(v, 0))
    desc = lambda f, y, x: np.stack([root(f[:, 1]) * 2, root(f[:, 3]) * 2, root(f[:, 12]), (f[:, 7] - f[:, 9]) / 10, (f[:, 9] - f[:, 11]) / 10, y / 25, x / 25], 1)
    j = NearestNeighbors(n_neighbors=20).fit(desc(b, yk, xk)).kneighbors(desc(a, y, x), return_distance=False)
    for s in seeds: q = X.copy(); q[gone] = V[j[np.arange(len(j)), np.random.default_rng(s).integers(0, 20, len(j))]]; out[f"G grain copy {s}"] = q
    kw = dict(max_iter=trees, learning_rate=.05, max_leaf_nodes=15, min_samples_leaf=40, l2_regularization=5, early_stopping=False, random_state=0)
    q = X.copy(); fold = rng0.integers(0, 4, len(b)); pk = np.zeros((len(b), 3)); pg = np.zeros((len(a), 3))
    for c in range(3):                                         # out-of-fold predictions for the shown pixels, so both sides are honest guesses
        for f in range(4): m = HistGradientBoostingRegressor(**kw).fit(b[fold != f], V[fold != f, c]); pk[fold == f, c] = m.predict(b[fold == f]); pg[:, c] += m.predict(a) / 4
    q[gone] = np.rint(np.clip(pg, 0, 255)); out["M model mean"] = q
    ds = lambda p, f: np.stack([root(p.mean(1)) * 3, (p[:, 0] - p[:, 1]) / 8, (p[:, 1] - p[:, 2]) / 8, root(f[:, 12])], 1)
    j = NearestNeighbors(n_neighbors=40).fit(ds(pk, b)).kneighbors(ds(pg, a), return_distance=False)
    for s in seeds: q = X.copy(); q[gone] = V[j[np.arange(len(j)), np.random.default_rng(100 + s).integers(0, 40, len(j))]]; out[f"D model draw {s}"] = q
    return out
def score(X, T, m, lit=40):
    a, b = X[m].astype(float).mean(1), T[m].astype(float).mean(1); L = b > lit
    return dict(fit=np.corrcoef(a, b)[0, 1] if a.std() else 0, error=np.abs(a - b).mean(), litdark=((a > lit) == L).mean(), close=(np.abs(X[m].astype(float) - T[m]).max(1) <= 8)[L].mean() if L.any() else np.nan)
