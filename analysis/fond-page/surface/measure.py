"""FOND: figures for the page about the list and the surface. WORK holds fond-fill.npz, written by fond_place.py and fond_fill.py in analysis/mnat-repo/solids/.
Run from the project folder: python3 analysis/fond-page/surface/measure.py WORK    needs numpy, scipy, numba"""
import sys; sys.path[:0] = ["analysis/mnat-repo/solids", "analysis/remesh-order"]
import contextlib, io, numpy as np
from fond_order import *
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
G = c.reshape(-1, 6, 3); full = (G >= 12).all(2); B = np.linalg.norm(G, axis=2); print("\n1. BRIGHTNESS of one corner sent twice, both with all three numbers")
for n_, i, j in (("third and fourth", 2, 3), ("first and sixth", 0, 5)):
    k = full[:, i] & full[:, j]; r = np.maximum(B[k, i], B[k, j]) / np.minimum(B[k, i], B[k, j]); print("  %-17s %d pairs: median ratio of the brighter to the darker %.2f; more than 1.5 in %.2f; angle between them %.2f degrees" % (n_, k.sum(), np.median(r), (r > 1.5).mean(), np.median(angle(G[k, i] / B[k, i][:, None], G[k, j] / B[k, j][:, None]))))
P = c.reshape(228, 200, 3); L = ok.reshape(228, 200); H = P / np.linalg.norm(P, axis=2, keepdims=True).clip(1e-9); print("\n2. ROWS: likeness of a pixel's colour (three numbers, mean taken off each) with the pixel above")
for n_, k in (("both of the list", L[1:] & L[:-1]), ("both of the lines", ~L[1:] & ~L[:-1]), ("one of each", L[1:] ^ L[:-1])): print("  %-18s %5d pairs: as sent %.2f, brightness evened %.2f" % (n_, k.sum(), *[np.corrcoef((X[1:][k] - X.mean((0, 1))).ravel(), (X[:-1][k] - X.mean((0, 1))).ravel())[0, 1] for X in (P, H)]))
print("\n3. FIRST 30 ROWS (squares 1 to 1000): is the list disturbed too? median angle, steps 1-2, 2-3, 3-4, 4-5, 5-6, 6-1")
for n_, a_, b_ in (("rows 1 to 30", 0, 1000), ("rows 31 to 228", 1000, 7600)): g_ = u.reshape(-1, 6, 3)[a_:b_]; print("  %-15s" % n_, [round(float(np.nanmedian(angle(g_[:, i], g_[:, (i + 1) % 6]))), 2) for i in range(6)])
z = np.load(sys.argv[1] + "/fond-fill.npz"); f, face, rk = z["box"], z["face"], z["rank"]; n = 64; O = np.array([1.25, 1.5, 1.4]); print("  placed in the surface: %d of the first 1000 squares, %d of the other 6600" % ((face < 1000).sum(), (face >= 1000).sum()))
m, lab = connected_components(coo_matrix((np.ones(3 * len(f)), (np.repeat(f[:, 0], 3), f[:, 1:].ravel())), (n**3,) * 2), False); print("\n4. PIECES of the surface, squares joined by a corner:", sorted(np.bincount(np.unique(lab[f[:, 0]], return_inverse=True)[1]))[::-1])
print("\n5. FREEDOM: places on a ray, within half a box of it, that lie in the list between the square before and the square after (both placed)")
R6 = remesh(6); idx = np.where(use)[0]; K, E, N = options(ray[use], O, n, R6, .5); at = {s: i for i, s in enumerate(idx)}; rows, all_ = [], []
for t in range(1, len(face) - 1):
    if face[t] not in at: continue
    i = at[face[t]]; e = E[i, :N[i]]; q = np.stack([e // n**2 % n, e // n % n, e % n], 1) + 1.; q[np.arange(len(q)), e // n**3] -= .5; d_ = np.linalg.norm(q - O, axis=1); s = (K[i, :N[i]] > rk[t - 1]) & (K[i, :N[i]] < rk[t + 1])
    if s.any(): rows.append((s.sum(), np.ptp(d_[s]), np.ptp(d_)))
rows = np.array(rows); print("  %d squares; places on the whole ray, spread %.0f boxes (median); places left: median %d, one only in %.2f of the squares; their spread: median %.1f boxes, under 2 boxes in %.2f, over 8 boxes in %.2f" % (len(rows), np.median(rows[:, 2]), np.median(rows[:, 0]), (rows[:, 0] == 1).mean(), np.median(rows[:, 1]), (rows[:, 1] < 2).mean(), (rows[:, 1] > 8).mean()))
print("\n6. SIZE of the squares: the angle between corners 1 and 3 as sent, over the angle between the middles of their boxes, median (FOND 4 to 7)")
half = len(ray) // 2; sel = use.copy(); sel[:half] = False; w = np.where(sel)[0]; g_ = u.reshape(-1, 6, 3)[w]; seen = angle(np.nanmean(np.stack([g_[:, 0], g_[:, 5]]), 0), np.nanmean(np.stack([g_[:, 2], g_[:, 3]]), 0)); seen2 = angle(g_[:, 1], g_[:, 4])
for D in (5, 6, 7):
    s, out, E, N = share(ray[w], O * 2. ** (D - 6), remesh(D)); nn = 2**D; k = out >= 0; e = E[np.where(k)[0], out[k]]; ax = e // nn**3; lo = np.stack([e // nn**2 % nn, e // nn % nn, e % nn], 1) + .5 - O * 2. ** (D - 6); A1 = lo.copy(); far = lo.copy(); I = np.arange(len(lo)); far[I, (ax + 1) % 3] += 1; far[I, (ax + 2) % 3] += 1; b1 = lo.copy(); b1[I, (ax + 1) % 3] += 1; b2 = lo.copy(); b2[I, (ax + 2) % 3] += 1
    un = lambda v: v / np.linalg.norm(v, axis=1, keepdims=True); want = (angle(un(lo), un(far)) + angle(un(b1), un(b2))) / 2; got = np.nanmean(np.stack([seen[k], seen2[k]]), 0); print("  %d halvings: share in order %.3f, sent %.2f degrees, boxes %.2f degrees, ratio %.2f" % (D, s, np.nanmedian(got), np.median(want), np.nanmedian(got / want)))
