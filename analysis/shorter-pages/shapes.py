"""The shapes one by one, the order of four lists, DUAL's four layers and the dots of the third channel. From the project folder:
nice python3 -B analysis/shorter-pages/shapes.py
The colours of the shapes are ours: dark for the first point sent, yellow for the last. DUAL is drawn from its raw colours."""
import sys; sys.path[:0] = ["analysis/shorter-pages", "tools"]
import matplotlib; from kit import *
V = "viewer/composites/"; rd = lambda p: np.fromfile(V + p + ".rgb", np.uint8).reshape(-1, 3).astype(float); g = np.random.default_rng(0)
def held(P, m, k=0): n = (len(P) - k) // m; return np.median(P[k:k + n * m].reshape(n, m, 3), 1)
def lit(P, t=25): return P[P.max(1) >= t]
cm = matplotlib.colormaps["plasma"]; col = lambda t: np.array(cm(.12 + .85 * np.asarray(t)))[..., :3] * 255
ct, si, cp, sp = np.cos(-.6), np.sin(-.6), np.cos(.38), np.sin(.38); VIEW = np.array([[ct, 0, si], [si * sp, cp, -ct * sp], [-si * cp, sp, ct * cp]])
mid = np.load("analysis/turned-shapes/stem-squares.npy")[:, :3] / 100; b1 = rd("series/breadth-1"); br = np.concatenate([rd("series/breadth-0"), b1]); l0, l1 = (held(rd(f"series/locus-{i}"), 6, 1) for i in (0, 1)); cu = rd("one-offs/cullet"); q = cu[:len(cu) // 6 * 6].reshape(-1, 6, 3)[:, [0, 1, 2, 4]]
A, B = rd("series/slim-0"), rd("series/slim-3")[5850:]; A = A[:len(B)]; a, e = A - A.mean(0), B - B.mean(0); u, w, vt = np.linalg.svd(e.T @ a); sl = (a + e @ (u @ vt)) / 2 + A.mean(0)
du = np.concatenate([rd(f"series/dual-{i}") for i in range(10)])[::2]; mo = rd("series/moth-0")
# 1. the whole of eight shapes, one large picture each
cells = [("BREADTH", "ball in two hollow balls", br), ("STEM", "ball, discs and a lump", mid[7:]), ("CULLET", "36 joined parts", q.mean(1)), ("DUAL", "solid in flat layers", du), ("LOCUS, one piece", "one solid piece", lit(np.concatenate([l0, l1]))), ("ROOT", "half of a LOCUS piece", lit(held(rd("one-offs/root"), 6, 1))), ("SLIM, averaged", "four clumps", sl), ("MOTH", "flat sheet", mo[::7])]
C, H = 490, 92; im, d = sheet(4 * (C + H + 18))
for i, (nm, what, P) in enumerate(cells):
    x, y = 5 + i % 2 * 500, i // 2 * (C + H + 18); words(d, x, y + 40, nm, INK, 38); words(d, x, y + 80, what, DIM, 34); y += H; X = P @ VIEW.T; X = X - (np.percentile(X, .2, 0) + np.percentile(X, 99.8, 0)) / 2; r = np.percentile(np.abs(X[:, :2]).max(1), 99.7) * 1.05; t = np.linspace(0, 1, len(X)); k = g.permutation(len(X))[:70000]; k = k[np.argsort(X[k, 2])]
    ink = col(t[k]) * (.5 + .5 * np.clip(X[k, 2] / r * .5 + .5, 0, 1))[:, None]; px = np.asarray(im).copy(); U, W = (x + C / 2 + X[k, 0] / r * C / 2).astype(int), (y + C / 2 - X[k, 1] / r * C / 2).astype(int); ok = (U > x) & (U < x + C - 2) & (W > y) & (W < y + C - 2)
    for dx in (0, 1):
        for dy in (0, 1): px[W[ok] + dy, U[ok] + dx] = ink[ok]
    im = Image.fromarray(px); d = ImageDraw.Draw(im); d.rectangle([x, y, x + C - 1, y + C - 1], outline="#3a3a38")
save(im.crop((0, 0, 1000, 1200)), "shapes-1.png"); save(im.crop((0, 1200, 1000, 2400)), "shapes-2.png")
# 2. a short run of three lists, and the boxes of DUAL
k0 = len(b1) // 2 // 90 * 90; k = 40 * 64; im, d = sheet(2 * (C + H + 18))
for i, (nm, what, R, kind) in enumerate((("BREADTH", "one ring of 88 frames", b1[k0:k0 + 88], "path"), ("STEM", "16 rows of 16 squares", mid[23544:23800], "path"), ("CULLET", "64 four-sided faces", q[k:k + 64], "faces"), ("DUAL", "eight boxes, one by one", None, "boxes"))):
    x, y = 5 + i % 2 * 500, i // 2 * (C + H + 18); words(d, x, y + 40, nm, INK, 38); words(d, x, y + 80, what, DIM, 34); y += H; d.rectangle([x, y, x + C - 1, y + C - 1], outline="#3a3a38")
    if kind == "boxes":
        lo, hi = du.min(0), du.max(0); half = (hi - lo).max() / 2 * 1.0; c = (lo + hi) / 2; box = ((du >= c) * [1, 2, 4]).sum(1); step = np.linspace(0, len(du) * .985, 500).astype(int); seen = []; [seen.append(z) for z in box[np.arange(0, len(du), 997)] if z not in seen]; print("DUAL boxes in order of first point", seen)
        for z in seen: K = np.flatnonzero(box == z); K = K[:: max(1, len(K) // 5000)]; Y = (du[K] + (np.sign(du[K].mean(0) - c) * 22) - c) @ VIEW.T; d.point([(x + C / 2 + p[0] / 165 * C / 2, y + C / 2 - p[1] / 165 * C / 2) for p in Y], fill=tuple(int(v) for v in col(seen.index(z) / 7)))
        for z in seen: p = (np.median(du[box == z], 0) + np.sign(du[box == z].mean(0) - c) * 22 - c) @ VIEW.T; words(d, x + C / 2 + p[0] / 165 * C / 2, y + C / 2 - p[1] / 165 * C / 2, str(seen.index(z) + 1), INK, 34, "mm")
        continue
    F = R.reshape(-1, 3); c = F.mean(0); ax = np.linalg.svd(F - c, full_matrices=False)[2]; Y = (R - c) @ ax[:2].T; Y = Y - (Y.reshape(-1, 2).max(0) + Y.reshape(-1, 2).min(0)) / 2; r = np.abs(Y).max() * 1.1; T = lambda p: (float(x + C / 2 + p[0] / r * C / 2), float(y + C / 2 - p[1] / r * C / 2)); n = len(Y)
    for j in range(n - (kind == "path")): d.line([T(p) for p in Y[j]] + [T(Y[j][0])] if kind == "faces" else [T(Y[j]), T(Y[j + 1])], fill=tuple(int(v * .85) for v in col(j / n)), width=3)
    if kind == "path": [d.ellipse([T(Y[j])[0] - 5, T(Y[j])[1] - 5, T(Y[j])[0] + 5, T(Y[j])[1] + 5], fill=tuple(int(v) for v in col(j / n))) for j in range(n)]
save(im, "orders.png")
# 3. DUAL: the points near each of its four depths, at their raw places, all four at one scale
im, d = sheet(2 * (C + 78))
for i, (z, nm) in enumerate(((16, "Layer 1, blue 12 to 19"), (37, "Layer 2, blue 33 to 40"), (59, "Layer 3, blue 55 to 62"), (88, "Layer 4, blue 84 to 91"))):
    x, y = 5 + i % 2 * 500, i // 2 * (C + 78); words(d, x, y + 44, nm, INK, 36); y += 62; K = (du[:, 2] >= z - 4) & (du[:, 2] <= z + 3); S = du[K]; print(nm, len(S), "points")
    for P_, c_ in ((du[::9], (52, 52, 56)), (S, (243, 243, 241))): px = np.asarray(im).copy(); U = (x + 250 - (P_[:, 0] - 124) * 1.95).astype(int).clip(x, x + C - 2); W = (y + 245 - (P_[:, 1] - 132) * 1.95).astype(int).clip(y, y + C - 2); [px.__setitem__((W + dy, U + dx), c_) for dx in (0, 1) for dy in (0, 1)]; im = Image.fromarray(px)
    d = ImageDraw.Draw(im); d.rectangle([x, y, x + C - 1, y + C - 1], outline="#3a3a38")
save(im, "dual-layers.png")
