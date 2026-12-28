"""course.py SCRATCH > course.txt : step 1. Model of the log spectrogram: steady filter F(pitch) + layer g(pitch + p(t)) + loudness a(t), by least squares; writes course.tsv.
Cells: 100 to 700 Hz, 48 steps an octave, half a second."""
from base import *; import sys; from scipy.sparse import csr_matrix, vstack, identity, hstack; from scipy.sparse.linalg import spsolve
W = sys.argv[1]; z = np.load(W + "/layer.npz"); f, t = z["f"], z["t"]; PER = 48; g0 = 100 * 2 ** (np.arange(0, int(PER * np.log2(7))) / PER); K = len(g0); rng = np.random.default_rng(5)
def cells(P):
    """log power in cells: rows pitch, columns half seconds"""
    n = int(202 * 2); P = gf(P, 1., axis=0); o = np.zeros((K, n)); w = np.clip((np.floor(t * 2)).astype(int), 0, n); L = np.stack([np.interp(g0, f, P[:, i]) for i in range(P.shape[1])]).T
    for j in range(n): o[:, j] = np.log(L[:, w == j].mean(1) + 1e-9)
    return o
T = (np.arange(404) + .5) / 2
def design(p, lo, n):
    """rows: cells of the columns of p; layer rows run from pitch step lo (below 100 Hz negative)"""
    m = len(p); r = np.arange(K)[:, None] + p[None] * PER / 12 - lo; i = np.floor(r).astype(int); u = r - i; row = np.arange(K * m).reshape(K, m); s = lambda j, v: csr_matrix((v.ravel(), (row.ravel(), j.ravel())), shape=(K * m, n))
    return s(i, 1 - u) + s(i + 1, u)
def fit(L, p, lam=3.):
    """least squares for F, g (curvature lightly held) and loudness (taken out by centring each column); gives share of the power explained, F, g, lo"""
    m = L.shape[1]; lo = int(np.floor(p.min() * PER / 12)) - 1; n = K + int(np.ceil((p.max() - p.min()) * PER / 12)) + 4; A = design(p, lo, n); Fm = csr_matrix((np.ones(K * m), (np.arange(K * m), np.repeat(np.arange(K), m))), shape=(K * m, K)); X = hstack([Fm, A]).tocsr(); y = L - L.mean(0)
    C = csr_matrix((np.full(K * m, 1 / np.sqrt(K)), (np.tile(np.arange(m), K), np.arange(K * m))), shape=(m, K * m)); CX = C @ X; N_ = (X.T @ X - CX.T @ CX).toarray(); b = X.T @ y.ravel()
    d = lambda k: np.diff(np.eye(k), 2, axis=0); P = np.zeros((K + n,) * 2); P[:K, :K] = d(K).T @ d(K); P[K:, K:] = d(n).T @ d(n); s = np.linalg.solve(N_ + lam * P + 1e-3 * np.eye(K + n), b); q = (X @ s).reshape(K, m); q -= q.mean(0); return 1 - ((y - q) ** 2).sum() / (y ** 2).sum(), s[:K], s[K:], lo
def held(L, course, blk, folds=5):
    """share explained in blocks NOT used for the fit"""
    e = s = 0; y = L - L.mean(0); ids = np.unique(blk)
    for k in range(folds):
        te = np.isin(blk, ids[k::folds]); _, Fs, g, lo = fit(L[:, ~te], course[~te]); r = np.arange(K)[:, None] + course[te][None] * PER / 12 - lo; q = Fs[:, None] + np.interp(r, np.arange(len(g)), g); q -= q.mean(0); e += ((y[:, te] - q) ** 2).sum(); s += (y[:, te] ** 2).sum()
    return 1 - e / s
if __name__ == "__main__":
    Z, G, Y = z["Z"], z["G"], z["Y"]; S = {"after the filter": cells(np.abs(Z) ** 2), "after the mask": cells(np.abs(Z * G) ** 2), "record alone": cells(np.abs(Y) ** 2)}; blk = (T // 4).astype(int); c = old(T) - old(48.); Q = np.arange(-20, 21) / 10
    print("1a. 2 to 94 s; share explained in blocks not used for the fit, by multiple of the carried-back course")
    k = (T > 4) & (T < 92)
    for n, L in S.items():
        v = np.array([held(L[:, k], q * c[k], blk[k]) for q in Q]); i = v.argmax(); ids = np.unique(blk[k]); gain = v[30] - v[20]; sh = []
        for _ in range(200): o = np.concatenate([np.flatnonzero(blk[k] == b) for b in rng.permutation(ids)]); Lq = L[:, k][:, o]; sh.append(held(Lq, c[k], blk[k]) - held(Lq, 0 * c[k], blk[k]))
        print("%-18s best at %+.1f (%.4f); 0: %.4f; +1: %.4f; -1: %.4f; +0.5: %.4f | gain at +1 over 0: %+.4f; blocks in another order: mean %+.4f, spread %.4f, highest %+.4f; as high %d of 200" % (n, Q[i], v[i], v[20], v[30], v[10], v[25], gain, np.mean(sh), np.std(sh), max(sh), (np.array(sh) >= gain).sum())); print("    " + " ".join("%+.1f:%.4f" % x for x in zip(Q[::2], v[::2]))); sys.stdout.flush()
    print("\n1b. blocks of 4 s; F and g from the other blocks, starting from the carried-back course"); full = old(T); grid = np.arange(-4, 4.01, .1); out = {}
    fake = np.concatenate([np.flatnonzero(blk == b) for b in rng.permutation(np.unique(blk))])
    for n, L in (*S.items(), ("mask, other order", S["after the mask"][:, fake])):
        res = []
        for b in np.unique(blk[(T > 1)]):
            te = blk == b; far = np.abs(blk - b) > 0; _, Fs, g, lo = fit(L[:, far & (T > 1)], full[far & (T > 1)]); y = L[:, te] - L[:, te].mean(0); E = np.zeros((len(grid), te.sum()))
            for j, d in enumerate(grid): r = np.arange(K)[:, None] + (full[te] + d)[None] * PER / 12 - lo; q = Fs[:, None] + np.interp(r, np.arange(len(g)), g); q -= q.mean(0); E[j] = ((y - q) ** 2).sum(0)
            m = te.sum(); d = grid[E.sum(1).argmin()]; bs = [grid[E[:, rng.integers(0, m, m)].sum(1).argmin()] for _ in range(40)]; res.append((b * 4 + 2, d, np.std(bs)))
        res = np.array(res); near = np.array([abs(r[1] - np.median(np.delete(res[max(0, i - 3):i + 4, 1], min(i, 3)))) for i, r in enumerate(res)]); ok = (res[:, 2] < .5) & (near < 1); out[n] = (res, ok)
        print("%-18s known blocks: 0-32 s %d/%d, 32-64 s %d/%d, 64-96 s %d/%d, 96-202 s %d/%d" % (n, *sum([[ok[u].sum(), u.sum()] for u in [(res[:, 0] >= a) & (res[:, 0] < e) for a, e in ((0, 32), (32, 64), (64, 96), (96, 203))]], []))); print("    distance from the carried-back course (semitones; * known): " + " ".join("%d:%+.1f%s" % (r[0], r[1], "*" if o else "") for r, o in zip(res, ok))); sys.stdout.flush()
    res, ok = out["after the mask"]; rf, of = out["after the filter"]
    with open("analysis/retio-fall/course.tsv", "w") as h:
        h.write("middle_s\tfallen_semitones\terror\tknown\tfallen_filter_only\terror_filter_only\tknown_filter_only\n")
        for r, o, s, u in zip(res, ok, rf, of): h.write("%d\t%.2f\t%.2f\t%d\t%.2f\t%.2f\t%d\n" % (r[0], old(r[0]) + r[1], r[2], o, old(s[0]) + s[1], s[2], u))
    print("\n1c. the course without the earlier one: eight rounds from another start (whole video, 2 to 202 s, after the mask)"); L = S["after the mask"][:, T > 2]; tt = T[T > 2]; bb = blk[T > 2]; ids = np.unique(bb); true = old(tt)
    for n, p in (("straight line", np.interp(tt, [2, 202], [old(2), old(202)])), ("line half as steep", .5 * np.interp(tt, [2, 202], [old(2), old(202)])), ("line rising", -np.interp(tt, [2, 202], [old(2), old(202)])), ("carried-back course", true)):
        for it in range(8):
            _, Fs, g, lo = fit(L, p); y = L - L.mean(0); new = []; wide = np.arange(-4, 4.01, .2)
            for b in ids:
                te = bb == b; e = []
                for d in wide: r = np.arange(K)[:, None] + (p[te] + d)[None] * PER / 12 - lo; q = Fs[:, None] + np.interp(r, np.arange(len(g)), g); q -= q.mean(0); e.append(((y[:, te] - q) ** 2).sum())
                new.append(np.interp(b * 4 + 2, tt, p) + wide[int(np.argmin(e))])
            m = np.array([np.median(new[max(0, i - 2):i + 3]) for i in range(len(new))]); p = np.interp(tt, ids * 4 + 2, gf(m, 1.5, mode="nearest"))
        d = p - true; d -= np.median(d); print("%-20s share explained %.4f; within 1 semitone of the carried-back course %.0f%% of the time; fall from 5 to 200 s: %.1f semitones (carried back %.1f); difference by 20 s: %s" % (n, fit(L, p)[0], 100 * (np.abs(d) < 1).mean(), np.interp(200, tt, p) - np.interp(5, tt, p), old(200) - old(5), " ".join("%+.1f" % np.interp(s, tt, d) for s in range(5, 201, 20)))); sys.stdout.flush()
