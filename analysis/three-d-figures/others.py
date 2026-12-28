"""Models for the 3D viewer that open from flat pictures on the pages of the other shapes. Each is drawn from the same numbers as its picture.
nice PYTHON -B analysis/three-d-figures/others.py EDGES OLDWORK PARTS [NAME ...]      from the project folder. PYTHON has numpy, scipy, matplotlib, PIL. Then viewer/clouds.py and wiki/build.py
EDGES holds edges-1.npy (analysis/breadth-point/spin.py), OLDWORK sheet-8-SMOOTH.npz (analysis/dual-faces/sheet.py, run in Blender 2.79b), PARTS parts.npz (analysis/blender-steps/avg.py). NAME: only these models.
All colours are ours unless a line says otherwise. FEND's y and z are turned round, as in fend-surface, so that it stands as in its pictures."""
import sys; sys.path[:0] = ["tools", "analysis/shorter-pages", "analysis/dual-page", "analysis/breadth-point", "analysis/point-source", "analysis/slim-mesh"]
import base64, numpy as np; from matplotlib import colormaps; from model import points, lines, faces, loop, save
EDGES, OLD, PARTS, *only = sys.argv[1:]; sys.argv = sys.argv[:1]; O = "analysis/three-d-figures/"; V = "viewer/composites/"; g = np.random.default_rng(0); INK, DIM, ORANGE, BLUE, GREY = "#f3f3f1", "#6a6a6e", "#ff8a3d", "#5aa9ff", "#8d8d92"
rd = lambda n: np.fromfile(V + n + ".rgb", np.uint8).reshape(-1, 3).astype(float); some = lambda X, n: X[np.sort(g.permutation(len(X))[:n])]; path = lambda P: np.stack([P[:-1], P[1:]], 1).reshape(-1, 3); order = lambda t, name="plasma": colormaps[name](.12 + .85 * np.asarray(t))[..., :3] * 255; fit = lambda P, c, w, at: (P - c) * w + at
def shaded(part, tints): part["tints"] = base64.b64encode(np.asarray(tints).round().clip(0, 255).astype(np.uint8).tobytes()).decode(); return part      # filled faces whose corners have colours of their own
def split(Q, tints=None): return Q.reshape(-1, 3), np.arange(len(Q) * Q.shape[1]).reshape(len(Q), -1)      # faces that share no corners, so that each can have its own colour

def four_clouds():
    br = np.concatenate([rd("series/breadth-0"), rd("series/breadth-1")]); sh = np.stack([br[g.permutation(len(br)), k] for k in range(3)], 1); lock = rd("one-offs/lock"); lock = lock[lock.max(1) >= 25]; parts, labels = [], []
    for i, (n, P) in enumerate((("BREADTH", br), ("BREADTH, shuffled", sh), ("LOCK", lock), ("SLIM 0", rd("series/slim-0")))):
        P = np.unique(P, axis=0) if i != 1 else P; P = some(P, 14000); at = np.array([64 + 127.5 * (i % 2), 184 - 122 * (i // 2), 127.5]); parts.append(points(n, fit(P, 127.5, .42, at), tints=P * .7 + 76, size=.8)); labels.append(((at[0], at[1] + 60, 127.5), n, i))
    save(O + "four-clouds.model.json", "Three videos and one shuffled list as points in space", parts, labels=labels, box=False, titles=True)      # the points have the colours of the videos, lightened

def list_orders():
    b1 = rd("series/breadth-1"); k0 = len(b1) // 2 // 90 * 90; mid = np.load("analysis/turned-shapes/stem-squares.npy")[:, :3] / 100; cu = rd("one-offs/cullet"); q = cu[:len(cu) // 6 * 6].reshape(-1, 6, 3)[:, [0, 1, 2, 4]][2560:2624]; parts, labels = [], []      # the same stretches as in analysis/shorter-pages/shapes.py
    for i, (n, R) in enumerate((("BREADTH, 88 frames", b1[k0:k0 + 88]), ("STEM, 16 rows of 16", mid[23544:23800]), ("CULLET, 64 faces", q))):
        F = R.reshape(-1, 3); c = (F.min(0) + F.max(0)) / 2; ax = np.linalg.svd(F - F.mean(0), full_matrices=False)[2]; ax[2] = np.cross(ax[0], ax[1]); Y = (R - c) @ ax.T; Y -= (Y.reshape(-1, 3).min(0) + Y.reshape(-1, 3).max(0)) / 2; at = np.array([(64, 184, 127.5), (191, 184, 127.5), (127.5, 60, 127.5)][i]); Y = Y / np.abs(Y).max() * 52 + at; m = len(Y)
        if Y.ndim == 2: parts.append(lines(n, path(Y), tints=np.repeat(order(np.arange(m - 1) / m), 2, 0)))
        else: parts.append(lines(n, np.concatenate([loop(f) for f in Y]), tints=np.repeat(order(np.arange(m) / m), 8, 0)))
        labels.append(((at[0], at[1] + 58, 127.5), n, i))
    save(O + "list-orders.model.json", "Short stretches of three lists, joined in the order sent", parts, labels=labels, box=False, titles=True)

def slim():
    from common import joined; X = joined(); R = 14130; L = lambda n: np.loadtxt(f"analysis/slim-mesh/{n}.csv", delimiter=",", skiprows=1)[:, 1:]; Q = L("squares").astype(int); C = L("corners"); W = L("corners-smoothed"); sent = Q[:, [0, 1, 3]].ravel(); K = np.array([np.median(X[2 + np.where(sent == c)[0]], 0) if (sent == c).any() else [np.nan] * 3 for c in range(len(C))])
    t = order((C[:, 2] - C[:, 2].min()) / np.ptp(C[:, 2])); ok = ~np.isnan(K[:, 0]); c = np.nanmedian(K, 0); r = np.nanpercentile(np.abs(K - c), 99.7); P = (K - c) / r * 52 + [64, 127.5, 127.5]; far = np.abs(P - [64, 127.5, 127.5]).max(1) < 62; ok &= far
    a, e = np.radians(30), np.radians(20); T = np.array([[np.cos(a), np.sin(a), 0], [-np.sin(a) * np.sin(e), np.cos(a) * np.sin(e), np.cos(e)], [np.sin(a) * np.cos(e), -np.cos(a) * np.cos(e), np.sin(e)]]); Y = (W - (W.max(0) + W.min(0)) / 2) @ T.T; Y = Y / np.abs(Y).max() * 56 + [191, 127.5, 127.5]      # the surface is seen as in the picture
    y, p = -.62, .42; cy, sy, cp, sp = np.cos(y), np.sin(y), np.cos(p), np.sin(p); P = (P - [64, 127.5, 127.5]) @ np.array([[cy, 0, sy], [sp * sy, cp, -sp * cy], [-cp * sy, sp, cp * cy]]).T + [64, 127.5, 127.5]; print("corners drawn in the cloud", ok.sum(), "of", (~np.isnan(K[:, 0])).sum())
    save(O + "slim-colours-surface.model.json", "SLIM: the corners placed by their colours, and the surface", [points("Colours of round 1", P[ok].clip(0, 255), tints=t[ok], size=1.2), shaded(faces("The surface", Y, Q), t)], labels=[((64, 197, 127.5), "Colours of round 1", 0), ((191, 197, 127.5), "The surface", 1)], box=False, titles=True)

def dual():
    from skin import points as dots; P = dots(); T = P[:591360].reshape(-1, 3, 3)[84400:84800]; q, f = split(T)
    k = np.sort(g.permutation(len(P))[:40000]); shade = np.clip(np.array([215, 215, 210]) * (1.02 - P[k, 2:] / 150), 30, 255) * .75; rest = lambda: points("All points, thinned", P[k], tints=shade, size=.7); C = T.reshape(-1, 3); m = (C.max(0) + C.min(0)) / 2; w = 100 / np.ptp(C, 0).max(); print("middle of the 400 triangles", C.mean(0).round(1), "enlarged", round(w / .47, 1), "times")
    put = [lambda X: (X - 127.5) * [-1, 1, -1] * .47 + [64, 127.5, 127.5], lambda X: (X - m) * [-1, 1, -1] * w + [191, 127.5, 127.5]]; Q, F = np.concatenate([put[0](q), put[1](q)]), np.concatenate([f, f + len(q)])      # half a turn, so that it stands as in its picture
    save(O + "dual-triangles.model.json", "DUAL: triangles 84,401 to 84,800 in their place, and enlarged", [points("All points, thinned", put[0](P[k]), tints=shade, size=.7), faces("The 400 triangles", Q, F, ORANGE), lines("Their sides", np.concatenate([loop(t) for t in put[1](T)]), "#ffd2a8")], labels=[((64, 200, 127.5), "In their place"), ((191, 200, 127.5), "Enlarged")], box=False, titles=True)
    M = np.array([124.3, 127.6]); s = 251.5 / 2; z0, z1 = max(0, P[:, 2].min()), P[:, 2].max(); x0, x1 = M[0] - s, M[0] + s
    ring = lambda y, x=(x0, x1), z=(z0, z1): loop([(x[0], y, z[0]), (x[1], y, z[0]), (x[1], y, z[1]), (x[0], y, z[1])]).clip(0, 255); strip = np.concatenate([ring(13.7, (11.1, 237.5)), ring(22.6, (11.1, 237.5)), np.array([(x, y, z) for x in (11.1, 237.5) for z in (z0, z1) for y in (13.7, 22.6)])])
    save(O + "dual-cube.model.json", "DUAL in the cube of its order: the two middles and the missing height", [rest(), lines("Middle of the cube", ring(127.6), ORANGE), lines("Middle of the object", ring(132.1), BLUE), lines("Height that is missing", strip, "#ffd27a"), lines("Top and bottom of the cube", np.concatenate([ring(M[1] - s), ring(M[1] + s)]), GREY)])

def fend():
    m = np.concatenate([rd(f"series/fend-{i}")[2:50002] for i in range(20)])[3 * 29403:][:303930 * 3].reshape(-1, 3, 3).mean(1); z = np.load(OLD + "/sheet-8-SMOOTH.npz"); x = z["V"][z["F"]].mean(1)[:289739].astype(float); up = lambda p: np.stack([p[:, 0], 255 - p[:, 1], 255 - p[:, 2]], 1); mz = 255 - 98; c = np.array([127.5, 127.5, mz]); n = 32000; parts = []
    for i, (name, p, at) in enumerate((("Calculated in Blender", x, 64), ("Sent in FEND", m, 191))): k = np.sort(g.permutation(len(p))[:n]); parts.append(points(name, fit(up(p[k]), c, .47, [at, 127.5, 127.5]), tints=order(k / len(p), "viridis"), size=.8))
    mids = np.concatenate([[[at, 67, 160], [at, 188, 160], [at - 60, 127.5, 160], [at + 60, 127.5, 160]] for at in (64, 191)]); parts.append(lines("Halves of the cube", mids, ORANGE))
    save(O + "fend-order.model.json", "FEND's second list: calculated, and as sent", parts, labels=[((64, 198, 127.5), "Calculated in Blender", 0), ((191, 198, 127.5), "Sent in FEND", 1)], box=False, titles=True)
    from scipy.spatial import cKDTree; C = np.load("analysis/dual-faces/chart3.npy").astype(float)[..., 2]
    def at(p): u, v = (p[:, 0] / 255 * 99).clip(0, 98.999), (p[:, 1] / 255 * 99).clip(0, 98.999); q, r = u.astype(int), v.astype(int); a, b = u - q, v - r; return C[r, q] * (1 - a) * (1 - b) + C[r, q + 1] * a * (1 - b) + C[r + 1, q] * (1 - a) * b + C[r + 1, q + 1] * a * b
    h = np.linspace(0, 255, 99 * 8 + 1); r, q = np.meshgrid(h, h); S = np.c_[r.ravel(), q.ravel(), np.zeros(r.size)]; S[:, 2] = at(S); Z = S[:, 2].reshape(r.shape); add = [S]      # as in analysis/fend-page/v2/figures.py
    for a in (0, 1):
        i = np.argwhere(np.abs(np.diff(Z, axis=a)) > 1); b = i + ([1, 0] if a == 0 else [0, 1]); pa, pb = (np.c_[r[k[:, 0], k[:, 1]], q[k[:, 0], k[:, 1]], Z[k[:, 0], k[:, 1]]] for k in (i, b)); add += [pa + (pb - pa) * t for t in np.arange(1, 8) / 8]
    T = cKDTree(np.concatenate(add)); off = [p[T.query(p)[0] > 8] for p in (m, x)]; print("off the sheet: sent", len(off[0]), "calculated", len(off[1])); w = np.linspace(0, 255, 100); R, Q = np.meshgrid(w, w, indexing="ij"); b = C.copy(); b[98:, 95:] = b[97, 95:]; b[99, 0] = b[98, 0]; G = up(np.c_[Q.ravel(), R.ravel(), b.ravel()])
    save(O + "fend-lid.model.json", "FEND: the squares away from chart 3", [points("Lid, as sent", up(off[0]), ORANGE, size=1.6), points("Lid, as calculated", up(off[1]), BLUE, size=1.6, hidden=True), points("Chart 3", G, tints=np.repeat(np.clip(60 + 120 * (np.quantile(G[:, 2], .99) - G[:, 2]) / np.ptp(np.quantile(G[:, 2], [.01, .99])), 50, 185)[:, None], 3, 1), size=.9)], box=False)

def ring():
    from spin import frames, L; E = np.load(EDGES + "/edges-1.npy"); P, k_, c = frames(1); C = np.array([111.2, 107, 109.]); r = np.hypot(E[..., 0], E[..., 1])      # as in analysis/breadth-point/figure.py
    for j in range(1, len(E)):
        if L(E[j, 0] - E[j, 1]) > 30 and 35 < r[j].min() < 60: break
    def face(k): m = np.flatnonzero(k_ == k); return np.array([P[m[c[m] == i]].mean(0) - C if (c[m] == i).any() else [np.nan] * 3 for i in range(4)])
    G = [face(9 + 16 * j + s) for s in range(16)]
    for s in range(16):
        n, b = G[(s + 1) % 16], G[s - 1]
        for i, o in ((3, n[0]), (2, n[1]), (0, b[3]), (1, b[2])):
            if np.isnan(G[s][i, 0]): G[s][i] = o
    t = 2 * np.pi * np.arange(17) / 16; e = E[j]; turn = lambda e, a: np.stack([np.cos(a) * e[0] - np.sin(a) * e[1], np.sin(a) * e[0] + np.cos(a) * e[1], np.full_like(a, e[2])], -1); u, v = turn(e[0], t), turn(e[1], t); w = .72; z = np.concatenate([u, v])[:, 2].mean(); swap = lambda X, at: np.stack([X[..., 0], X[..., 2] - z, -X[..., 1]], -1) * w + [at, 127.5, 127.5]      # blue, the height, points upwards
    calc = np.concatenate([path(u), path(v), np.stack([u[1:16], v[1:16]], 1).reshape(-1, 3)]); axis = np.array([[0, 0, z - 60], [0, 0, z + 60]]); print("ring", j, "face", 9 + 16 * j + 1, "as counted from 1")
    save(O + "breadth-ring.model.json", "One ring of BREADTH: calculated, and as sent", [lines("Calculated ring", swap(calc, 64), "#a5a5a2"), lines("Ring in the video", swap(np.concatenate([loop(q) for q in G[1:]]), 191), BLUE), lines("First edge and first face", np.concatenate([swap(e, 64), swap(loop(G[0]), 191)]), ORANGE), lines("Axis", np.concatenate([swap(axis, 64), swap(axis, 191)]), INK)], labels=[((64, 187, 127.5), "Calculated", 0), ((191, 187, 127.5), "In the video", 1)], box=False, titles=True)

def diagonal():
    P = rd("one-offs/diagonal"); T = P.reshape(-1, 3, 3); q, f = split(T); lit = np.clip(np.repeat(T.mean(1), 3, 0) * 1.5, 0, 255); save(O + "diagonal-triangles.model.json", "DIAGONAL as 14,700 triangles", [shaded(faces("Triangles", q, f), lit)])      # the colours of the video, brightened 1.5 times

def point():
    from faces import load; X = load(); six = [53, 125, 280, 281, 282, 283]; F = X[:len(X) // 6 * 6].reshape(-1, 6, 3)[:, [0, 1, 2, 4]]; ok = np.isfinite(F).all((1, 2)); big = np.arange(len(F)) // 16; box = np.isin(big, six) & ok; me = box & (big == 281); q, f = split(F[box & ~me]); a, b = split(F[me]); rest = some(F[ok & ~box].mean(1), 9000); print("faces of the box known:", int(box.sum()), "middle", F[box].reshape(-1, 3).mean(0).round(1))
    c = F[box].reshape(-1, 3); m = (c.max(0) + c.min(0)) / 2; w = 90 / np.ptp(c, 0).max(); put = [lambda X: (X - 127.5) * .47 + [64, 127.5, 127.5], lambda X: (X - m) * w + [191, 127.5, 127.5]]; two = lambda q, f: (np.concatenate([u(q) for u in put]), np.concatenate([f, f + len(q)])); print("enlarged", round(w / .47, 1), "times")
    save(O + "point-box.model.json", "POINT: the box of six larger faces in its place, and enlarged", [faces("The box, five faces", *two(q, f), BLUE), faces("Larger face 282", *two(a, b), ORANGE), points("The small faces, thinned", put[0](rest), "#5c6472", size=.6)], labels=[((64, 200, 127.5), "In its place"), ((191, 200, 127.5), "Enlarged")], box=False, titles=True)

def stem():
    Z = np.load(PARTS + "/parts.npz"); M = [Z[k].mean((0, 2)) for k in ("d0", "lump", "d1", "d2", "d3", "d4", "d5", "d6", "d7", "half", "big", "rest")]; X = np.concatenate(M); mid = np.median(np.concatenate(M[-3:]), 0); print("squares", len(X)); save(O + "stem-order.model.json", "STEM, one round in the order sent", [points("One round, averaged", (X - mid) * 6 + 127.5, tints=order(np.arange(len(X)) / len(X), "viridis"), size=.8)], box=False)

for f in (four_clouds, list_orders, slim, dual, fend, ring, diagonal, point, stem):
    if not only or f.__name__ in only: f()
