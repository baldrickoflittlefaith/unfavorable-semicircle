"""Second check, written apart from spin.py. BREADTH 1: a corner and the same corner one face later (6 entries). If 16 faces are one edge turned about an axis, one fixed rule takes the first point to the second.
The rule is left free (any 3 x 3 matrix and shift, 12 numbers), learned on the first half and tested on the second. Nobody tells it that it is a turn.   python lead_turn.py COLOURS.npy   (N x 3)"""
import sys, numpy as np
P = np.load(sys.argv[1]).reshape(-1, 3).astype(float); n = len(P); print(n, "frames, average", P.mean(0).round(1)); f = np.arange(n)
def pairs(late, ph): e = (f * 102 + ph) // 90; at = np.full(e[-1] + late + 1, -1); at[e] = f; b = at[e + late]; ok = b >= 0; return f[ok], b[ok]
def fit(a, b):
    X = np.c_[P[a], np.ones(len(a))]; w = np.ones(len(a), bool); half = len(a) // 2; w[half:] = False
    for cut in (60, 40, 25, 15, 10, 8, 8, 8): M, *_ = np.linalg.lstsq(X[w], P[b[w]], rcond=None); r = np.linalg.norm(X @ M - P[b], axis=1); w = (r < cut) & (np.arange(len(a)) < half)
    return M, np.mean(r[half:] < 8), np.median(r[half:]), r
far = lambda a, b: np.linalg.norm(P[a] - P[b], axis=1)
best = max(((fit(*pairs(6, ph))[1], ph) for ph in range(0, 90, 6))); ph = best[1]; print("where the left-out corners fall: best of 15 places", best)
for late in (3, 4, 5, 6, 7, 8, 9, 12, 18, 24, 48, 90, 96, 102):
    a, b = pairs(late, ph); M, s, med, r = fit(a, b); A = M[:3].T; h = len(a) // 2; still = np.mean(far(a, b)[h:] < 8); print("%3d entries later: %5.1f%% of the second half within 8 levels (without any rule %4.1f%%), middle miss %.1f" % (late, 100 * s, 100 * still, med), end="")
    if late % 6 == 0: print("   turn %.2f degrees, sizes %s" % (np.degrees(np.arctan2(A[1, 0] - A[0, 1], A[0, 0] + A[1, 1])), np.linalg.svd(A)[1].round(3)), end="")
    print()
    if late == 6: print(np.round(A, 3), "shift", M[3].round(2), "fixed point in red and green", np.linalg.solve(np.eye(2) - A[:2, :2], M[3, :2]).round(2))
