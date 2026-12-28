"""An independent check of the seasons that passed: a separate, simpler program places gaps and is scored on hidden videos.
Shares no code with the other programs here. Input: order and colours from season-*-program.csv (the positions are not read).
Beam search: each video goes 1 to 61 places after the last; it gains if it resembles the pixel one row above (or two, if that is empty).
A random fifth is hidden: it is neither fitted nor used as a neighbour, and only its likeness to the pixel above is scored.
Score: 1 - (difference to the pixel above) / (difference to pixels 8 to 20 columns aside in the same row above). 0 = no picture.
Mark, set before the first run: the true order above all six copies (3 cut in pieces of 20 to 60 videos, 3 shuffled).
Run: nice python3 -B analysis/straighten/coordinator_check.py SEASON WIDTH"""
import csv, glob, sys
import numpy as np
S, W = sys.argv[1], int(sys.argv[2]); SEASON = S
rows = list(csv.DictReader(open(glob.glob(f"analysis/straighten/season-{S}-*-program.csv")[0])))
rows.sort(key=lambda r: int(r["position"]))
X = np.array([[int(r["colour"][k:k + 2], 16) for k in (0, 2, 4)] for r in rows], float)
J, B = 60, 160
cost = np.r_[0, 5 + .12 * np.arange(1, J + 1)]
def run(X, seed):
    n = len(X); rng = np.random.default_rng(seed); hid = rng.random(n) < .2
    ref = X[rng.integers(0, n, 300)]; s = 12.
    dens = lambda d: np.exp(-d / s)
    bg = np.array([dens(abs(ref - x).sum(1)).mean() for x in X]) + 1e-4
    L = 3 * W + J + 2; hist = np.full((1, L, 3), np.nan); g = np.zeros(1, int); sc = np.zeros(1)   # hist[k, -1] = last place
    num = np.zeros(1); den = np.zeros(1); cnt = np.zeros(1, int)
    for i in range(n):
        x = X[i]; m = len(g); tot = (sc[:, None] - cost[None]); G = g[:, None] + np.arange(J + 1)[None]
        # place = last + 1 + jump; the pixel above lies W places before it
        up = hist[:, L - W: L - W + J + 1]; up2 = hist[:, L - 2 * W: L - 2 * W + J + 1]
        a = np.where(np.isnan(up), up2, up)
        if not hid[i]:
            d = abs(a - x).sum(2); r = np.where(np.isnan(d), 0, np.log(.8 * dens(np.nan_to_num(d)) / bg[i] + .2)); tot = tot + r
        elif i: tot[:, 1:] = -1e9                                                  # a hidden video follows the last directly
        f, gg = tot.ravel(), G.ravel(); o = np.lexsort((-f, gg)); o = o[np.r_[True, np.diff(gg[o]) > 0]]
        o = o[np.argsort(-f[o])[:B]]; p, j = o // (J + 1), o % (J + 1)
        num, den, cnt = num[p], den[p], cnt[p]
        if hid[i]:
            side = np.r_[-20:-7, 8:21]; q = L - W + side
            u = up[p, 0]; z = np.nanmean(abs(hist[p][:, q] - x).sum(2), 1) if i > 2 * W else np.full(len(p), np.nan)
            ok = ~np.isnan(u[:, 0]) & ~np.isnan(z); num = num + np.where(ok, abs(u - x).sum(1), 0); den = den + np.where(ok, z, 0); cnt = cnt + ok
        idx = np.arange(L)[None] + j[:, None] + 1; H = np.where((idx < L)[..., None], hist[p[:, None], np.minimum(idx, L - 1)], np.nan)
        if not hid[i]: H[:, -1] = x
        hist, g, sc = H, gg[o], f[o]
    k = sc.argmax(); return 1 - num[k] / den[k], g[k], cnt[k]
def pieces(n, seed):
    r = np.random.default_rng(seed); c = [0]
    while c[-1] < n: c.append(c[-1] + r.integers(20, 61))
    q = [np.arange(a, min(b, n)) for a, b in zip(c, c[1:])]; r.shuffle(q); return np.concatenate(q)
np.seterr(all="ignore"); import warnings; warnings.simplefilter("ignore")
n = len(X); out = []
for name, o in [("true order", np.arange(n))] + [(f"pieces {k}", pieces(n, k)) for k in (11, 12, 13)] + [(f"shuffled {k}", np.random.default_rng(k).permutation(n)) for k in (21, 22, 23)]:
    v, lost, c = run(X[o], 5); out.append(v); print(f"season {S}, {W} wide, {name}: hidden score {v:.3f}, {lost} gaps placed, {c} hidden videos scored", flush=True)
print("above all copies:", out[0] > max(out[1:]), f"lead {out[0] - max(out[1:]):.3f}")
