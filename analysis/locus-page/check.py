"""LOCUS's main numbers, worked out again from the frames, without using the earlier results.
nice python3 -B analysis/locus-page/check.py FOLDER_FOR_w.npz > analysis/locus-page/check.txt"""
import numpy as np
from scipy.spatial import ConvexHull
V = "viewer/composites/series/locus-%d.rgb"; H = 131025; rng = np.random.default_rng(3)
raw = [np.fromfile(V % i, np.uint8).reshape(-1, 3).astype(np.float32) for i in range(16)]
print("1. FRAMES a video", sorted({len(a) for a in raw}), "all together", sum(map(len, raw)))
black = [a.max(1) < 60 for a in raw]; print("   near-black frames a video", [int(b.sum()) for b in black], "share %.4f" % np.mean([b.mean() for b in black]))
d = np.abs(np.diff(raw[0], axis=0)).sum(1); d[black[0][1:] | black[0][:-1]] = np.nan; print("2. HOLD (LOCUS 0): average change of red, green and blue together from frame n to n+1, black frames left out, for n = 0, 1 ... 5 past a multiple of 6:", [round(float(np.nanmean(d[k::6])), 2) for k in range(6)])
def held(a):
    b = a[1:1 + 6 * H].copy(); b[b.max(1) < 60] = np.nan; b = np.concatenate([b, np.full((6 * H - len(b), 3), np.nan, np.float32)]).reshape(-1, 6, 3)
    ok = ~np.isnan(b[..., 0]); n = ok.sum(1); return np.where(n[:, None] > 0, np.nan_to_num(b).sum(1) / np.maximum(n, 1)[:, None], np.nan)
C = [np.concatenate([held(raw[2 * k]), held(raw[2 * k + 1])]) for k in range(8)]; good = lambda x: ~np.isnan(x[:, 0]); A = C[0]
print("3. COPIES. held colours a copy", len(A), "| points of copy 1 lie this far from its middle (RMS, each direction)", np.nanstd(A, 0).round(1))
Ms = []
for k in range(8):
    B = C[k]; ok = good(A) & good(B); X = np.c_[A[ok], np.ones(ok.sum())]; M = np.linalg.lstsq(X, B[ok], rcond=None)[0]; e = (B[ok] - X @ M).std(0); Ms.append(M)
    s = np.random.default_rng(1).permutation(ok.sum()); Y = B[ok][s]; es = (Y - X @ np.linalg.lstsq(X, Y, rcond=None)[0]).std(0)
    print("   copy %d: left over %s, mean %.2f | same colours in shuffled order: %.1f | %s, stretch %s" % (k + 1, e.round(2), e.mean(), es.mean(), "mirrored" if np.linalg.det(M[:3]) < 0 else "turned", np.linalg.svd(M[:3])[1].round(3)))
# copies 2, 3 and 5 are the single mirrors
ax = []
for k in (1, 2, 4):
    U = (Ms[k][:3] + Ms[k][:3].T) / 2; w, v = np.linalg.eigh(U); n = v[:, 0] * np.sign(v[np.abs(v[:, 0]).argmax(), 0]); ax.append(n); print("4. MIRROR of copy %d: facing" % (k + 1), n.round(3), "values", w.round(2))
ax = np.array(ax); print("   angles between the mirrors", [round(float(np.degrees(np.arccos(abs(ax[i] @ ax[j])))), 2) for i, j in ((0, 1), (0, 2), (1, 2))])
Q = np.linalg.svd(ax); Q = Q[0] @ Q[2]
print("   which mirrors make each copy (mirror 1, 2, 3; -1 = mirrored):"); [print("     copy", k + 1, np.diag(Q @ Ms[k][:3].T @ Q.T).round(3)) for k in range(8)]
c = np.linalg.solve((np.eye(3) - Ms[7][:3]).T, Ms[7][3]); print("   point where they meet", c.round(2))
lean = np.degrees(np.arccos(np.abs(ax).max(1))); print("   each mirror's angle from the nearest colour direction", lean.round(1), "nearest", np.abs(ax).argmax(1))
P = (A[good(A)] - c) @ Q.T; P *= np.sign(np.median(P, 0)); lo, hi = np.percentile(P, [.1, 99.9], 0)
print("5. ONE PIECE along the mirrors' directions, in levels: from", lo.round(1), "to", hi.round(1), "size", (hi - lo).round(1), "cells", ((hi - lo) / 4.96).round(1)); print("   share of its points on the other side of each mirror", (P < 0).mean(0).round(3), "of any", (P < 0).any(1).mean().round(3))
R = np.concatenate([x[good(x)] for x in C]); a, b = np.percentile(R, [.1, 99.9], 0); print("   whole shape, red green blue: from", a.round(), "to", b.round())
def turn(X):   # smallest rectangle round a flat outline
    h = X[ConvexHull(X).vertices]; t = np.radians(np.arange(0, 90, .25)); return min((float(np.ptp(h @ [np.cos(u), np.sin(u)]) * np.ptp(h @ [-np.sin(u), np.cos(u)])), float(np.degrees(u))) for u in t)[1]
def trim(X): i = np.floor(X / 2).astype(int); u, inv, n = np.unique(i, axis=0, return_inverse=True, return_counts=True); return X[n[inv.ravel()] >= 12]
G = A[good(A)]; print("6. OUTLINE of the piece as posted: tightest rectangle turned by (red-green, red-blue, green-blue)", [turn(trim(G[:, p])) for p in ([0, 1], [0, 2], [1, 2])]); print("   the same seen along the mirrors' directions", [turn(trim(P[:, p])) for p in ([0, 1], [0, 2], [1, 2])])
S = np.nanmean(np.stack([(C[k] - Ms[k][3]) @ np.linalg.inv(Ms[k][:3]) for k in range(8)]), 0)
q = S[good(S)]; f = lambda X, n, L: float(abs(np.exp(2j * np.pi * (X @ n) / L).mean())); L = np.arange(3, 20, .02); J = q[::4]
print("7. REPEATS along each mirror's direction, averaged piece (0 none, 1 perfect):")
for n in ax: z = np.array([f(J, n, l) for l in L]); o = np.argmax(z * (L < 8)); print("   strongest repeat under 8 levels: %.2f levels, %.3f" % (L[o], z[o]))
r = rng.normal(size=(200, 3)); r /= np.linalg.norm(r, axis=1)[:, None]; r = r[np.abs(r @ ax.T).max(1) < np.cos(np.radians(8))]; z = [max(f(J, n, l) for l in np.arange(4.8, 5.11, .05)) for n in r]
print("   %d other directions, best repeat 4.8 to 5.1 levels: middle %.4f, highest %.4f" % (len(r), np.median(z), max(z)))
import sys; np.savez(sys.argv[1] + "/w.npz", S=S, Q=Q, c=c, ax=ax, M=np.array(Ms), C=np.array(C, np.float32))

# added after a fresh reader's questions
lo, hi = np.percentile(G, [.1, 99.9], 0); print("8. ONE PIECE as posted, red green blue: size", (hi - lo).round(1), "from", lo.round(1), "to", hi.round(1))
b = black[0]; e = np.flatnonzero(np.diff(np.r_[0, b.astype(int), 0])); run = e[1::2] - e[::2]; print("9. BLACK frames of LOCUS 0: length of runs", np.bincount(run)[:8].tolist(), "| place in the group of six", np.bincount((np.flatnonzero(b) - 1) % 6, minlength=6).tolist(), "| held colours with no readable frame, a copy", [int((~good(x)).sum()) for x in C])
i = np.floor((q[:, :2] - np.percentile(q[:, :2], .1, 0)) / 8).astype(int); print("10. LOWEST and HIGHEST blue in columns 8 levels wide (red down, green across), 2nd and 98th percentile")
for w in (2, 98): print("\n".join("   " + " ".join("%4.0f" % np.percentile(q[(i == (r, g)).all(1), 2], w) if (i == (r, g)).all(1).sum() > 60 else "   ." for g in range(i[:, 1].max() + 1)) for r in range(i[:, 0].max() + 1)), "\n")
print("11. FRAMES with all three numbers under 10, a video", [int((a.max(1) < 10).sum()) for a in raw], "| 10 to 59", [int(((a.max(1) >= 10) & (a.max(1) < 60)).sum()) for a in raw])
print("12. HELD COLOURS that are black throughout: where the other copies say the point should be")
for k in range(8):
    w = ~good(C[k]) & good(S); X = S @ Ms[k][:3] + Ms[k][3]
    if w.any(): print("   copy %d: %d missing, by video %s | lowest of red, green, blue: 5, 50, 95 percent %s | same for all its points %s | of points with lowest under 14: %.2f missing, %d points; 14 to 18: %.3f, over 18: %.5f" % (k + 1, w.sum(), [int(w[:H].sum()), int(w[H:].sum())], np.percentile(X[w].min(1), [5, 50, 95]).round(1), np.nanpercentile(X.min(1), [5, 50, 95]).round(1), w[X.min(1) < 14].mean(), (X.min(1) < 14).sum(), w[(X.min(1) >= 14) & (X.min(1) < 18)].mean(), w[X.min(1) >= 18].mean()))
    if w.any(): i = np.flatnonzero(w); print("      position in the list: runs of", np.bincount(np.diff(np.flatnonzero(np.diff(np.r_[0, w.astype(int), 0])))[::2]).nonzero()[0][:12].tolist(), "held colours, first", int(i[0]), "last", int(i[-1]), "| middle place", X[w].mean(0).round(), "spread", X[w].std(0).round())
print("13. BLACK STRETCHES, 60 frames or more with every frame black")
for v, a in enumerate(raw):
    e = np.flatnonzero(np.diff(np.r_[0, black[v].astype(int), 0]))
    for x, y in zip(e[::2], e[1::2]):
        if y - x >= 60: print("   LOCUS %d: %d frames from frame %d, %d:%02d:%02d" % (v, y - x, x, x // 108000, x // 1800 % 60, x // 30 % 60))
