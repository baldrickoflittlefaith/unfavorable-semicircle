"""Steps 8 and 9 of CHECKS.txt.  ... solid.py [FOLDER for the points]"""
import sys, numpy as np
sys.path.insert(0, "analysis/stem-size"); from widths import *
Q = unrepeat(load("stem")).astype(float); V = Q[:len(Q) // 5 * 5].reshape(-1, 5, 3)[:, 2:].mean(1); R = 245160 // 5; print(len(V), "values;", len(V) / R, "rounds of", R)
A = V[7:R]; parts = [A]; idx = np.arange(len(A)); print("round 1 spread, levels (standard deviation):", A.std(0).round(2))
for k in (1, 2, 3):
    B = V[7 + k * R:(k + 1) * R]; m = len(B); a = np.c_[A[:m], np.ones(m)]; odd = np.arange(m) // 1000 % 2 == 1
    M = np.linalg.lstsq(a[odd], B[odd], rcond=None)[0]; e = B[~odd] - a[~odd] @ M; r2 = 1 - (e ** 2).sum() / ((B[~odd] - B[~odd].mean(0)) ** 2).sum(); L = M[:3].T; u, s, vt = np.linalg.svd(L); rot = u @ np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]) @ vt
    ang = np.degrees(np.arccos((np.trace(rot) - 1) / 2)); ax = np.array([rot[2, 1] - rot[1, 2], rot[0, 2] - rot[2, 0], rot[1, 0] - rot[0, 1]]); ax /= np.linalg.norm(ax); print(f"round {k + 1}: {m} values, held-out share explained {r2:.4f}, typical miss {np.sqrt((e ** 2).mean()):.2f} levels; singular values {s.round(3)}, determinant {np.linalg.det(L):+.3f}; turn {ang:.1f} degrees about {ax.round(3)}, {np.degrees(np.arccos(abs(ax.sum()) / 3 ** .5)):.0f} degrees from grey; shift {M[3].round(1)}")
    # solid fit only: rotation, one scale, shift, on odd; scored on even
    ca, cb = A[:m][odd].mean(0), B[odd].mean(0); X, Y = A[:m] - ca, B - cb; u, s, vt = np.linalg.svd(Y[odd].T @ X[odd]); D = np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]); r = u @ D @ vt; c = (s * np.diag(D)).sum() / (X[odd] ** 2).sum(); e = Y[~odd] - c * X[~odd] @ r.T; print(f"   turn + one scale only: held-out {1 - (e ** 2).sum() / ((Y[~odd] - Y[~odd].mean(0)) ** 2).sum():.4f}, scale {c:.3f}")
    h = np.random.default_rng(1).integers(500, m - 500, 20); w = []
    for j in h: z = np.roll(B, j, 0); w.append(1 - ((z[~odd] - a[~odd] @ np.linalg.lstsq(a[odd], z[odd], rcond=None)[0]) ** 2).sum() / ((z[~odd] - z[~odd].mean(0)) ** 2).sum())
    print(f"   same fit with the round slid by a random amount, best of 20: {max(w):.3f}"); q = np.full(A.shape, np.nan); q[:m] = Y @ r / c + ca; parts.append(q)
G = np.nanmean(np.array(parts), 0); print("7 first values:", V[:7].round(0).tolist())
if len(sys.argv) > 1: np.save(sys.argv[1] + "/points.npy", G)
