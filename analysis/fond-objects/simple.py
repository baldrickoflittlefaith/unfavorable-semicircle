"""Part 3: is FOND's body a simple combination? python3 -B simple.py WORK STEP     STEP: rays (3b), standard (3c), pieces (3a); each runs its known cases first and FOND only if they pass"""
from find import *
from scipy.spatial import ConvexHull
from scipy.optimize import least_squares
import time
W, STEP = sys.argv[1:3]
def seen(G, c, X, n=60):
    ok = np.ones(len(X), bool)
    for t in np.linspace(0, 1, n): ok &= G[tuple(np.rint(c + t * (X - c)).astype(int).T)]
    return ok
def hub(G, m=400, seed=0):
    X = np.argwhere(G).astype(float); d = ND.distance_transform_edt(G); C = X[d[tuple(X.astype(int).T)] >= min(2, d.max())]; r = np.random.default_rng(seed); C = C if len(C) <= m else C[r.choice(len(C), m, replace=False)]; q = X[r.choice(len(X), min(2000, len(X)), replace=False)]
    v = np.array([seen(G, c, q).mean() for c in C]); c = C[int(v.argmax())]; near = np.argwhere(G[tuple(slice(int(a) - 2, int(a) + 3) for a in c)]) + c - 2; v = [seen(G, p, q).mean() for p in near]; return near[int(np.argmax(v))].astype(float), seen(G, near[int(np.argmax(v))].astype(float), X).mean()
def others(OLD, n, seed):
    "models of the collection with triangles, same loss, half to twice FOND's volume"
    K = pickle.load(open(OLD + "/slim-model/col.pkl.keep", "rb")); rng = np.random.default_rng(seed); out = []
    for i in rng.permutation(len(K)):
        G = from_mesh(K[i][1], K[i][2], rng)
        if 5000 <= G.sum() <= 21000: out.append((K[i][0], G))
        if len(out) == n: break
    return out
# ---- standard bodies as triangles on a ball
def norm(V): return V / np.linalg.norm(V, axis=1, keepdims=True)
def hull(V): V = norm(np.asarray(V, float)); return V, ConvexHull(V).simplices
def halve(V, F):
    V = [tuple(v) for v in V]; ix = {}; G = []
    def mid(a, b):
        k = (min(a, b), max(a, b))
        if k not in ix: ix[k] = len(V); m = np.add(V[a], V[b]); V.append(tuple(m / np.linalg.norm(m)))
        return ix[k]
    for a, b, c in F: x, y, z = mid(a, b), mid(b, c), mid(c, a); G += [(a, x, z), (b, y, x), (c, z, y), (x, y, z)]
    return np.array(V), np.array(G)
def bodies():
    g = (1 + 5**.5) / 2; B = {}; cu = np.array(list(itertools.product((-1, 1), repeat=3)), float); oc = np.r_[np.eye(3), -np.eye(3)]; ico = np.array([p for a in (-1, 1) for b in (-g, g) for p in ((0, a, b), (a, b, 0), (b, 0, a))]); B["tetrahedron, 4"] = hull([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]); B["octahedron, 6"] = hull(oc)
    B["cube with middles, 14"] = hull(np.r_[cu, oc * 3]); B["icosahedron, 12"] = hull(ico); V, F = hull(ico); B["dodecahedron with middles, 32"] = hull(np.r_[V[F].mean(1), V * 3]); B["octahedron halved, 18"] = halve(*B["octahedron, 6"]); B["icosahedron halved, 42"] = halve(*B["icosahedron, 12"])
    q = []; m = []                                        # cube halved once: 26 corners, 24 squares with middles
    for a in range(3):
        for s in (-1, 1):
            for i in (-1, 0, 1):
                for j in (-1, 0, 1): p = np.zeros(3); p[a] = s; p[(a + 1) % 3] = i; p[(a + 2) % 3] = j; q.append(tuple(p))
            for i in (-.5, .5):
                for j in (-.5, .5): p = np.zeros(3); p[a] = s; p[(a + 1) % 3] = i; p[(a + 2) % 3] = j; m.append(tuple(p))
    q = norm(np.array(sorted(set(q)))); m = norm(np.array(m)); T = []; Vv = np.r_[q, m]
    for i, c in enumerate(m):
        k = np.argsort(-(q @ c))[:4]; e1 = norm((q[k[0]] - c)[None])[0]; e2 = np.cross(c, e1); k = k[np.argsort(np.arctan2((q[k] - c) @ e2, (q[k] - c) @ e1))]; T += [(26 + i, k[z], k[(z + 1) % 4]) for z in range(4)]
    B["cube halved, with middles, 50"] = Vv, np.array(T)
    for s, r in ((8, 6), (12, 8)):
        V = [(0, 0, 1)] + [(np.sin(np.pi * i / r) * np.cos(2 * np.pi * j / s), np.sin(np.pi * i / r) * np.sin(2 * np.pi * j / s), np.cos(np.pi * i / r)) for i in range(1, r) for j in range(s)] + [(0, 0, -1)]; id_ = lambda i, j: 1 + (i - 1) * s + j % s; F = []
        for j in range(s):
            F += [(0, id_(1, j), id_(1, j + 1)), (len(V) - 1, id_(r - 1, j + 1), id_(r - 1, j))]
            for i in range(1, r - 1): F += [(id_(i, j), id_(i + 1, j), id_(i + 1, j + 1)), (id_(i, j), id_(i + 1, j + 1), id_(i, j + 1))]
        B[f"sphere {s} x {r}, {len(V)}"] = np.array(V, float), np.array(F)
    return B
KD = 2500; _i = np.arange(KD) + .5; DIR = np.stack([np.sin(np.arccos(1 - 2 * _i / KD)) * np.cos(np.pi * (1 + 5**.5) * _i), np.sin(np.arccos(1 - 2 * _i / KD)) * np.sin(np.pi * (1 + 5**.5) * _i), 1 - 2 * _i / KD], 1)
class Rays:
    def __init__(s, G): f = G.astype(np.float32); s.B = ND.gaussian_filter(f, .7); h = ND.gaussian_filter(f, 1.2); s.g = [ND.sobel(h, a) for a in range(3)]
    def __call__(s, c, U=DIR):
        "distance of the surface from c in every direction (first way out), and how squarely the ray meets it"
        t = np.arange(0, 60, .5); P = c + t[:, None, None] * U; v = ND.map_coordinates(s.B, P.reshape(-1, 3).T, order=1, mode="constant").reshape(len(t), len(U)); k = (v < .5).argmax(0).clip(1); j = np.arange(len(U)); v0, v1 = v[k - 1, j], v[k, j]; R = np.maximum(t[k] - .5 * (.5 - v1) / np.maximum(v0 - v1, 1e-6), .5)
        g = np.stack([ND.map_coordinates(q, (c + R[:, None] * U).T, order=1) for q in s.g], 1); return R, np.abs((g * U).sum(1) / (np.linalg.norm(g, axis=1) + 1e-9)).clip(.08)
def weights(V, F):
    "for a body on the ball: inverse matrices of its triangles"
    return np.linalg.inv(V[F].transpose(0, 2, 1))
def fit(V, F, IV, A, R, co, U=DIR):
    "best corner distances for the body turned by A; deviation across the surface in every direction"
    u = U @ A; KD = len(U); b = np.einsum("fij,kj->fki", IV, u); f = b.min(2).argmax(0); lam = b[f, np.arange(KD)]; w = R * co; M = np.zeros((KD, len(V))); M[np.arange(KD)[:, None], F[f]] = lam; y = 1 / R; D = M * (R * w)[:, None]; e = R * w * y
    x = np.linalg.solve(D.T @ D + 1e-6 * np.eye(len(V)), D.T @ e)
    for _ in range(2): d = np.abs(D @ x - e); h = 1 / np.maximum(d, .5); x = np.linalg.solve((D * h[:, None]).T @ D + 1e-6 * np.eye(len(V)), (D * h[:, None]).T @ e)
    return D @ x - e, x
def tilt(p): return Rotation.from_rotvec(p).as_matrix()
def middles(G, m=400):
    "four points from which nearly as much of the body is seen as from the best one, far apart"
    c, v = hub(G, m); X = np.argwhere(G).astype(float); r = np.random.default_rng(2); q = X[r.choice(len(X), 2000)]; P = np.r_[c[None], X[r.choice(len(X), 1200)]]; e = np.array([seen(G, p, q, 40).mean() for p in P]); P = P[e >= .97 * e[0]]; k = [0]
    while len(k) < 4 and len(P) > len(k): d = np.linalg.norm(P[:, None] - P[k], axis=2).min(1); k.append(int(d.argmax()))
    return P[k]
def standard(G, M, B, turns=800, keep=10, rivals=True):
    T = Rotation.random(turns, random_state=11).as_matrix(); ray = Rays(G); few = DIR[::4]; Q = [ray(c, few) for c in M]; res = {}
    for nm, (V, F) in B.items():
        IV = weights(V, F); s = np.array([[np.mean(np.minimum(np.abs(fit(V, F, IV, A, *q, few)[0]), 2.)) for A in T] for q in Q])
        def better(h, i):
            A0 = T[i]; c0 = M[h]; f = lambda p: fit(V, F, IV, tilt(p[:3] / 10) @ A0, *ray(c0 + p[3:], few), few)[0]; o = least_squares(f, np.zeros(6), loss="soft_l1", f_scale=.5, diff_step=.02, x_scale=1., bounds=([-6.] * 6, [6.] * 6), max_nfev=8)
            p = o.x; A = tilt(p[:3] / 10) @ A0; d, x = fit(V, F, IV, A, *ray(c0 + p[3:])); return float((np.abs(d) < .75).mean()), c0 + p[3:], A, x
        top = max((better(*np.unravel_index(j, s.shape)) for j in np.argsort(s, axis=None)[:keep]), key=lambda t: t[0]); rng = np.random.default_rng(5); res[nm] = (top[0], max(standard(G, M, {j: hull(rng.normal(size=(len(V), 3)))}, turns, keep, False)[j][0] for j in range(3)) if rivals and top[0] >= .9 else np.nan, top)
    return res
def field_of(V, F, x):
    IV = weights(V, F)
    def f(X):
        if len(X) > 20000: return np.concatenate([f(p) for p in np.array_split(X, len(X) // 15000)])
        b = np.einsum("fij,kj->fki", IV, X); j = b.min(2).argmax(0); return 1 - (b[j, np.arange(len(X))] * x[F[j]]).sum(1)
    return f
if __name__ == "__main__":
    if STEP in ("standard", "standard-arms", "standard-fond"):
        B = {n: b for n, b in bodies().items() if not n.startswith(("sphere", "tetra", "octahedron, 6"))}; names = list(B); rng = np.random.default_rng(13); good = bad = 0
        def show(kind, name, G):
            r = standard(G, middles(G), B); o = sorted(r, key=lambda n: -r[n][0]); t = [n for n in o if r[n][0] >= .9 and r[n][0] - r[n][1] >= .05]; print(f"{kind}\t{name}\tbest: {o[0]} {r[o[0]][0]:.3f} (corners at random {r[o[0]][1]:.3f})\tmark met by: {t or '-'}\t" + "; ".join(f"{n} {r[n][0]:.3f}/{r[n][1]:.3f}" for n in names), flush=True); return t, r
        if STEP == "standard":
            for j in range(10):
                nm = names[j % len(names)]; V, F = B[nm]; G = np.zeros(1)
                while not (5000 <= G.sum() <= 21000 and G.sum() < .15 * np.prod(np.ptp(np.argwhere(G), 0) + 1)): x = 1 / np.exp(rng.normal(0, .8, len(V))); G = from_field(field_of(V, F, x / x.min()), rng)
                good += nm in show("standard", f"{nm}, {G.sum()} corners", G)[0]
            print("known cases in which the right body meets the mark:", good, "of 10")
        if STEP == "standard-arms":
            for c in pickle.load(open(W + "/cases-three.pkl", "rb")):
                if c["kind"] == "arms": bad += bool(show("arms", c["name"], c["G"])[0])
            print("bodies with arms that meet the mark:", bad, "of 10")
        if STEP == "standard-fond": show("FOND", "FOND", fond())       # only after both gates
# ---- 3a: union of convex pieces with 8 faces each
def pieces(G, k, seed, steps=400, faces=8):
    from scipy.cluster.vq import kmeans2
    rng = np.random.default_rng(seed); X = np.argwhere(G).astype(np.float32); c0 = X.mean(0); d = ND.distance_transform_edt(~G) + ND.distance_transform_edt(G); P = np.argwhere(d < 12).astype(np.float32); y = G[tuple(P.astype(int).T)].astype(np.float32); P -= c0; X = X - c0
    cen, lab = kmeans2(X[rng.choice(len(X), min(4000, len(X)), replace=False)], k, seed=int(rng.integers(1 << 31)), minit="++"); lab = np.argmin(((X[:, None] - cen) ** 2).sum(2), 1); W_, H = np.zeros((k, faces, 3), np.float32), np.zeros((k, faces), np.float32)
    for i in range(k):
        q = X[lab == i]; q = q if len(q) > 5 else X[rng.choice(len(X), 50)]; m = q.mean(0); E = np.linalg.eigh(np.cov((q - m).T))[1].T; N = np.r_[E, -E, norm(rng.normal(size=(faces - 6, 3)))]; W_[i] = N; H[i] = np.quantile((q - m) @ N.T, .95, axis=0) + N @ m
    near = d[tuple((P + c0).astype(int).T)] < 3; pn, pf = np.where(near)[0], np.where(~near)[0]; ma = [np.zeros_like(W_), np.zeros_like(H)]; va = [np.zeros_like(W_), np.zeros_like(H)]
    for t in range(1, steps + 1):
        j = np.r_[rng.choice(pn, 3500), rng.choice(pf, 1500)] if len(pf) else rng.choice(pn, 5000); p, z = P[j], y[j]; beta = 1 + 3 * t / steps; D = H[None] - (p @ W_.reshape(-1, 3).T).reshape(len(p), k, faces); a = D.argmin(2); s = np.take_along_axis(D, a[..., None], 2)[..., 0]
        e = np.exp(beta * (s - s.max(1, keepdims=True))); e /= e.sum(1, keepdims=True); u = (e * s).sum(1); g = 1 / (1 + np.exp(-np.clip(beta * u, -30, 30))) - z; r = (g[:, None] * e) / len(p); gh = np.zeros_like(H); gw = np.zeros_like(W_)
        for i in range(k):
            gh[i] = np.bincount(a[:, i], r[:, i], minlength=faces)
            for q in range(3): gw[i, :, q] = -np.bincount(a[:, i], r[:, i] * p[:, q], minlength=faces)
        lr = .4 * (1 - t / steps) + .02
        for v, gr, i, l in ((W_, gw, 0, lr / 15), (H, gh, 1, lr)): ma[i] = .9 * ma[i] + .1 * gr; va[i] = .99 * va[i] + .01 * gr ** 2; v -= l * (ma[i] / (1 - .9 ** t)) / (np.sqrt(va[i] / (1 - .99 ** t)) + 1e-6)
        n = np.linalg.norm(W_, axis=2, keepdims=True); W_ /= n; H /= n[..., 0]
    A = np.argwhere(np.ones(G.shape, bool)).astype(np.float32) - c0; m = np.zeros(len(A), bool)
    for i in range(k): m |= (A @ W_[i].T <= H[i]).all(1)
    m = m.reshape(G.shape); return (m & G).sum() / (m | G).sum(), W_, H, c0
def curve(G): return [max(pieces(G, k, s)[0] for s in range(2)) for k in range(1, 11)]
if __name__ == "__main__" and STEP in ("pieces", "rays"):
    OLD = sys.argv[3]; C = [c for c in pickle.load(open(W + "/cases.pkl", "rb")) if c["kind"] == "arms"]; O = others(OLD, 60, 60)
    if STEP == "rays":
        ok = 0; V, F = bodies()["icosahedron halved, 42"]
        for j in range(10): rng = np.random.default_rng([31, j]); V2, F2 = halve(V, F) if j % 2 else (V, F); x = 1 / np.exp(rng.normal(0, .3, len(V2))); G = from_field(field_of(V2, F2, x / x.min()), rng); s = hub(G)[1]; ok += s >= .97; print("ball moved in and out", len(V2), int(G.sum()), f"{s:.3f}", flush=True)
        v = [hub(G)[1] for n, G in O]; print("60 other models: seen from the best point, middle %.3f, at 0.97 or more %d, at 0.95 or more %d" % (np.median(v), sum(np.array(v) >= .97), sum(np.array(v) >= .95))); a = [hub(c["G"])[1] for c in C]; print("bodies with arms:", np.round(a, 3)); print("known cases that meet the mark:", ok, "of 10"); print("FOND: %.3f" % hub(fond())[1] if ok >= 9 else "GATE NOT PASSED: FOND not tried")
    if STEP == "pieces":
        ok = 0
        for c in C: v = curve(c["G"]); ok += max(v) >= .9; print(c["name"], np.round(v, 3), flush=True)
        print("known cases that meet the mark:", ok, "of 10", flush=True)
        if ok >= 9:
            print("FOND", np.round(curve(fond()), 3), flush=True); R = np.array([curve(G) for n, G in O]); print("60 other models: share with 0.90 or more at k of 1 to 10", (R >= .9).mean(0).round(2), "| at any k", (R.max(1) >= .9).mean().round(2)); print("   middle", np.median(R, 0).round(3))
        else: print("GATE NOT PASSED: FOND not tried")
