"""Test 2b of CHECKS.txt: FEND's squares off the sheet, by distance in space.   PY -B fend19b.py DUALFACES_WORK OLDBLENDER_WORK > fend19b.txt"""
import bisect; from fend19 import *
g = np.linspace(0, 255, 99 * 8 + 1); r, q = np.meshgrid(g, g); P = np.c_[r.ravel(), q.ravel(), np.zeros(r.size)]; P[:, 2] = sheet(P)
# steep places: points between neighbours along the blue axis as well
Z = P[:, 2].reshape(r.shape); add = [P]
for ax in (0, 1):
    d = np.diff(Z, axis=ax); i = np.argwhere(np.abs(d) > 1); a = i; b = i + ([1, 0] if ax == 0 else [0, 1]); n = 8; pa = np.c_[r[a[:, 0], a[:, 1]], q[a[:, 0], a[:, 1]], Z[a[:, 0], a[:, 1]]]; pb = np.c_[r[b[:, 0], b[:, 1]], q[b[:, 0], b[:, 1]], Z[b[:, 0], b[:, 1]]]; add += [pa + (pb - pa) * t for t in np.arange(1, n) / n]
T = cKDTree(np.concatenate(add)); em, ex = T.query(m, workers=2)[0], T.query(x, workers=2)[0]; print("distance in space to the sheet: FEND middle %.2f, 90%% %.2f, 99%% %.2f; calculated middle %.2f, 90%% %.2f, 99%% %.2f" % (*np.quantile(em, [.5, .9, .99]), *np.quantile(ex[:STOP], [.5, .9, .99])))
def rising(v):
    t = []
    for u in v: k = bisect.bisect_left(t, u); t[k:k + 1] = [u]
    return len(t)
def edge(p): return np.minimum.reduce([p[:, 0], p[:, 1], 255 - p[:, 0], 255 - p[:, 1]])
rng = np.random.default_rng(1)
for lim in (5, 8, 12):
    a, b = np.flatnonzero(em > lim), np.flatnonzero(ex > lim); bs = b[b < STOP]; A, B = m[a], x[b]; t = cKDTree(B); d, j = t.query(A); d2 = cKDTree(A).query(x[bs])[0]; print(f"\nLIMIT {lim}: FEND {len(a)}, calculated before the stop {len(bs)}, all {len(b)} | FEND's with a calculated one within 2, 3 levels: {(d <= 2).mean():.3f} {(d <= 3).mean():.3f} | the other way: {(d2 <= 2).mean():.3f} {(d2 <= 3).mean():.3f}")
    for n, f in (("turned by half", lambda p: np.c_[255 - p[:, 0], 255 - p[:, 1], p[:, 2]]), ("mirrored in red", lambda p: np.c_[255 - p[:, 0], p[:, 1:]]), ("mirrored in green", lambda p: np.c_[p[:, 0], 255 - p[:, 1], p[:, 2]]), ("blue + 8", lambda p: p + [0, 0, 8]), ("blue - 8", lambda p: p - [0, 0, 8])): c = f(B); print("    control, calculated %s: %.3f; the other way %.3f" % (n, (cKDTree(c).query(A)[0] <= 3).mean(), (cKDTree(A).query(c[b < STOP])[0] <= 3).mean()))
    ok = d <= 3; v = b[j[ok]]; print("  ORDER: rank likeness %.4f; longest rising chain %.3f of %d pairs; list reversed %.3f; a random calculated one within 3 levels %.3f" % (spearmanr(a[ok], v)[0], rising(v) / ok.sum(), ok.sum(), rising(-v) / ok.sum(), rising([b[rng.choice(l)] for l in t.query_ball_point(A[ok], 3)]) / ok.sum()))
    rest = a[~ok]
    if len(rest) > 5:
        def cl(i): t2 = cKDTree(m[i]); return np.mean([any(k != n and abs(i[k] - i[n]) <= 50 for k in l) for n, l in enumerate(t2.query_ball_point(m[i], 3))])
        pool = np.flatnonzero((em > 3) & (em <= lim)); ran = [cl(np.sort(rng.choice(pool, len(rest), False))) for _ in range(20)] if len(pool) > len(rest) else [0]; print("  REST: %d squares (%.2f%% of the list), distance to the sheet %.1f in the middle, 90%% under %.1f, highest %.1f; with another of the rest beside it %.2f, drawn at random %.2f to %.2f; distance to the edge of the chart, middle %.1f" % (len(rest), 100 * len(rest) / len(m), np.median(em[rest]), np.quantile(em[rest], .9), em[rest].max(), cl(rest), min(ran), max(ran), np.median(edge(m[rest]))))
    G = np.c_[B[:, :2], np.ones(len(B))]; k = np.linalg.lstsq(G, B[:, 2], rcond=None)[0]; h = A[ok][:, 2] - np.c_[A[ok][:, :2], np.ones(ok.sum())] @ k; print("  ONE PLANE through the calculated ones: spread %.2f; FEND's paired ones around the same plane: mean %.2f, spread %.2f; blue on the plane at the chart's four corners: %s" % ((B[:, 2] - G @ k).std(), h.mean(), h.std(), [round(float(k @ [u, w, 1]), 1) for u in (0, 255) for w in (0, 255)]))
RIM = np.concatenate([C3[0], C3[-1], C3[:, 0], C3[:, -1]]); print("\nTHE CHART'S RIM: blue %.0f to %.0f, middle %.0f; around the plane of the skin %.1f (mean), %.1f (spread)" % (RIM[:, 2].min(), RIM[:, 2].max(), np.median(RIM[:, 2]), (RIM[:, 2] - np.c_[RIM[:, :2], np.ones(len(RIM))] @ k).mean(), (RIM[:, 2] - np.c_[RIM[:, :2], np.ones(len(RIM))] @ k).std()))
