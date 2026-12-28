"""N1: the second layer as a picture enlarged by repeated pixels.   nice PYTHON -B analysis/breadth-hidden/scale.py WORK > analysis/breadth-hidden/scale.txt   (after hues.py)"""
import sys, numpy as np
z = np.load(sys.argv[1] + "/hues.npz"); en, h, p = z["en"], z["h"], z["p"]; W0 = 1376; N = W0 * 213; G = np.full(N, -1); k = (en >= 0) & (en < N) & (p > .95); G[en[k]] = h[k]; M = G.reshape(213, W0); rng = np.random.default_rng(0)
def pairs(M, sel):
    a, b = M[sel, :-1], M[sel, 1:]; ok = (a >= 0) & (b >= 0); return (ok & (a == b)).sum(0).astype(float), ok.sum(0).astype(float)
def same(n, r, a): s = np.floor((np.arange(n) + a) * r + 1e-9); return np.diff(s) == 0
def fit(e, n, lo, hi, size):
    best = []; L = len(e) + 1; q = .93; u = e.sum() / n.sum()
    # log odds of "same" (agree .97) against "other" (agree u) for every pair; the best line of repeats takes the largest sum
    w = e * np.log(.97 / u) + (n - e) * np.log(.03 / (1 - u))
    for S in np.arange(lo, hi, .1):
        r = S / size
        for a in np.arange(0, 1 / r, .02 / r): best.append((w[same(L, r, a)].sum(), S, a))
    return sorted(best, reverse=True)
def rep(nm, M, lo, hi):
    L = M.shape[1]; e, n = pairs(M, slice(0, None, 2)); b = fit(e, n, lo, hi, L); s, S, a = b[0]; e2, n2 = pairs(M, slice(1, None, 2)); m = same(L, S / L, a); f = lambda e, n, m: (round(e[m].sum() / n[m].sum(), 3), round(e[~m].sum() / n[~m].sum(), 3))
    top = [(x[1], x[2]) for x in b if x[0] > s - 3]; print(f"{nm}: source size {S:.1f} for {L} (ratio {S/L:.4f}), offset {a:.2f}; within 3 log units of the best: size {min(x[0] for x in top):.1f} to {max(x[0] for x in top):.1f}, {len(top)} settings; repeats {m.sum()}"); print("   agreement of repeats and of others: searched half", f(e, n, m), "held-out half", f(e2, n2, m)); i = rng.permutation(L - 1); c = fit(e[i], n[i], lo, hi, L); mc = same(L, c[0][1] / L, c[0][2]); print("   control, pairs shuffled: best", c[0], "held-out", f(e2[i], n2[i], mc)); print("   repeats that agree under 0.8 (index, share):", [(int(x), round(e2[x] / n2[x], 2)) for x in np.flatnonzero(m & (n2 > 5)) if e2[x] / n2[x] < .8][:20]); return S, a
if __name__ == "__main__": X = rep("COLUMNS", M, 900, 1200); Y = rep("ROWS", M.T, 110, 150)
