"""S1: is BREADTH a list of edges, each turned about an axis in 16 steps? Leaves the edges in WORK/edges-0.npy and edges-1.npy.   nice PYTHON -B analysis/breadth-point/spin.py WORK > analysis/breadth-point/spin.txt"""
import numpy as np, sys, warnings; sys.path.insert(0, "analysis/breadth-point"); from places import raw; from list import C6, entry, L
warnings.simplefilter("ignore"); W = sys.argv[1] if len(sys.argv) > 1 else "."; S = 414; END = np.array([0, 1, 1, 0]); STEP = np.array([0, 0, 1, 1]); rng = np.random.default_rng(0)
def frames(v, shift=0):
    """frame colours, group counted from frame 0, corner 0-3"""
    P = raw(v).astype(float); e = entry(S, np.arange(len(P))); return P, e // 6 + shift, C6[e % 6]
def rot(t, ax, sg):
    c, s = np.cos(t), np.sin(t) * sg; M = np.zeros((len(t), 3, 3)); i, j = (ax + 1) % 3, (ax + 2) % 3; M[:, ax, ax] = 1; M[:, i, i] = M[:, j, j] = c; M[:, i, j] = -s; M[:, j, i] = s; return M
def model(P, g, c, start, cen, stretch=1., ax=2, sg=1, N=16, perm=None):
    """turn every frame back to step 0, average by (band, end) -> edges (bands x 2 x 3), prediction for every frame, band, copies"""
    k = g - start; b = k // N; st = k % N; st = st if perm is None else perm[np.maximum(b, 0), st]; D = np.ones(3); D[(ax + 1) % 3] = stretch; M = rot(2 * np.pi * (st + STEP[c]) / N, ax, sg); q = (P - cen) / D; back = np.einsum("nji,nj->ni", M, q)
    ok = b >= 0; n = b.max() + 1; key = b * 2 + END[c]; A = np.stack([np.bincount(key[ok], back[ok, i], n * 2) for i in range(3)], 1); m = np.bincount(key[ok], minlength=n * 2); A /= m[:, None]
    pred = np.einsum("nij,nj->ni", M, A[np.maximum(key, 0)]) * D + cen; return A.reshape(n, 2, 3), pred, b, ok
def score(P, pred, ok): return 1 - ((P - pred)[ok] ** 2).sum() / ((P - P[ok].mean(0))[ok] ** 2).sum(), float(np.sqrt(((P - pred)[ok] ** 2).sum(1).mean())), float(np.median(L((P - pred)[ok])))
def fit(P, g, c, start, **k):
    """centre and stretch by a coarse-to-fine search on the miss"""
    cen = np.median(P, 0); st = 1.; f = lambda cen, st: score(P, *(lambda r: (r[1], r[3]))(model(P, g, c, start, cen, st, **k)))[1]; best = f(cen, st); ax = k.get("ax", 2); I = [(ax + 1) % 3, (ax + 2) % 3]
    for d in (4, 2, 1, .5, .2, .1):
        go = True
        while go:
            go = False
            for i in I + [3]:
                for s in (-1, 1):
                    q, t = cen.copy(), st
                    if i < 3: q[i] += s * d
                    else: t += s * d / 100
                    x = f(q, t)
                    if x < best - 1e-6: best, cen, st, go = x, q, t, True
    return cen, st
if __name__ == "__main__":
    CLEAN = 48849                                          # BREADTH 0: from here the bands are clean (4th addition)
    P1, g1, c1 = frames(1); P0, g0, c0 = frames(0); h = 60000; m = g0 >= CLEAN; first = P0[~m], g0[~m], c0[~m]; P0, g0, c0 = P0[m], g0[m] - CLEAN, c0[m]
    cen, st = fit(P1[:h], g1[:h], c1[:h], 9); print("axis fitted on the first 60,000 frames of BREADTH 1: red %.1f, green %.1f, red/green stretch %.3f" % (cen[0], cen[1], st))
    for v, (P, g, c), s in ((1, (P1, g1, c1), 9), (0, (P0, g0, c0), 0)):
        A, pred, b, ok = model(P, g, c, s, cen, st); e = score(P, pred, ok); Q = np.full((g.max() + 1, 4, 3), np.nan); Q[g, c] = P; tw = np.concatenate([L(Q[:-1, 3] - Q[1:, 0]), L(Q[:-1, 2] - Q[1:, 1])]); kk = np.tile((np.arange(len(Q) - 1) - s) % 16 != 15, 2) & ~np.isnan(tw); noise = np.sqrt((tw[kk] ** 2).mean() / 2)
        r = (P - pred) ** 2; q = np.stack([np.bincount(b[ok], P[ok, i]) for i in range(3)], 1) / np.bincount(b[ok])[:, None]; t = np.bincount(b[ok], ((P - q[b]) ** 2).sum(1)[ok]); u = np.bincount(b[ok], r.sum(1)[ok])
        print(f"BREADTH {v}{' from group 48,849' if v == 0 else ''}: {ok.sum()} frames, explained {e[0]:.4f}, miss {e[1]:.2f} levels (middle {e[2]:.2f}); noise from the copies of one corner {noise:.2f} (middle {np.median(tw[kk]) / 2 ** .5:.2f}); {len(A)} edges; bands with 90% explained {np.mean(1 - u / t > .9):.3f}, middle band {np.median(1 - u / t):.3f}"); np.save(f"{W}/edges-{v}.npy", A)
    print("RIVALS on the same frames of BREADTH 0, centre and stretch fitted anew on its first 60,000, scored on all"); H = (P0[:h], g0[:h], c0[:h]); sc = lambda s, *a, **k: score(a[0], *(lambda r: (r[1], r[3]))(model(*a, s, *k.pop("cs"), **k)))
    def rival(nm, start=0, **k): cc, ss = fit(*H, start, **k); e = sc(start, P0, g0, c0, cs=(cc, ss), **k); print(f"   {nm:44s} explained {e[0]:.4f}, miss {e[1]:.2f} (middle {e[2]:.2f})", flush=True)
    rival("the hypothesis, fitted here"); rival("axis parallel to red", ax=0); rival("axis parallel to green", ax=1); rival("turning the other way", sg=-1); rival("bands started 8 faces later", start=-8); rival("bands started 1 face later", start=-15); rival("faces shuffled inside each band", perm=np.argsort(rng.random((g0.max() // 16 + 2, 16)), 1))
    for N in (8, 12, 15, 17, 20, 24, 32): rival(f"{N} steps, best start", start=min((sc(s, *H, cs=(cen, st), N=N)[1], s) for s in range(N))[1], N=N)
    P, g, c = first; e = sc(1, P, g, c, cs=(cen, st)); print(f"first part of BREADTH 0 (before group 48,849), same model: explained {e[0]:.3f}, miss {e[1]:.2f}")
