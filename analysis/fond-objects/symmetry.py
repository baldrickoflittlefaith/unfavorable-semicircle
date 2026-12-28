"""Part 1, second half: is FOND's body its own mirror image or its own image after a turn? And the large compound arm cut again farther out. python3 -B symmetry.py WORK > symmetry.txt"""
from find import *
W = sys.argv[1]; _i = np.arange(1500) + .5; HALF = np.stack([np.sin(np.arccos(1 - _i / 1500)) * np.cos(np.pi * (1 + 5**.5) * _i), np.sin(np.arccos(1 - _i / 1500)) * np.sin(np.pi * (1 + 5**.5) * _i), 1 - _i / 1500], 1)
def act(n, deg): return np.eye(3) - 2 * np.outer(n, n) if deg == 0 else Rotation.from_rotvec(np.radians(deg) * n).as_matrix()
def own(G):
    b = Body(G); Z, n = centred(G); m = solid(Z, n); N, s = m["N"], float(n); V = np.zeros(1); out = {}; rng = np.random.default_rng(1)
    for deg, nm in ((0, "mirror"), (180, "turn by 180"), (120, "turn by 120"), (90, "turn by 90")):
        sc = lambda p, X: iou(X, Z, N, s, m["vol"] * len(X) / b.V, act(p[:3] / np.linalg.norm(p[:3]), deg), s, b.c - s * (act(p[:3] / np.linalg.norm(p[:3]), deg) @ m["c"]) + p[3:])
        v = np.array([sc(np.r_[u, 0, 0, 0], b.s1) for u in HALF]); best = 0
        for i in np.argsort(-v)[:12]:
            p = np.r_[HALF[i], 0, 0, 0]; q = sc(p, b.s2); h = 1.
            for t in range(300):
                z = p + rng.normal(size=6) * np.r_[.08, .08, .08, 1, 1, 1] * h; y = sc(z, b.s2)
                if y > q: p, q = z, y
                h = max(.1, h * .99)
            best = max(best, sc(p, b.X))
        out[nm] = best
    return out
show = lambda o: "  ".join(f"{k} {v:.2f}" for k, v in o.items())
print("overlap of a body with its own image, best plane or axis (1 = symmetric)"); print("FOND:", show(own(fond())))
C = pickle.load(open(W + "/cases-two.pkl", "rb")); q = own(from_field(lambda X: np.where(X[:, 0] > 0, 1, 0) * 0 + np.maximum(arms(3)(X), arms(3)(X * [-1, 1, 1])), np.random.default_rng(4))); print("known case, arms doubled by a mirror:", show(q))
for c in C:
    if c["kind"] == "arms": print(c["name"], show(own(c["G"])), flush=True)
G = fond(); hub = np.array([34., 34, 35]); X = np.argwhere(G); r = np.linalg.norm(X - hub, axis=1)
for R in range(20, 31, 2): H = G.copy(); H[tuple(X[r < R].T)] = False; l, k = ND.label(H, ND.generate_binary_structure(3, 3)); print("outside", R, "boxes from the hub:", [(int((l == i).sum()), ((np.argwhere(l == i).mean(0) - hub) / np.linalg.norm(np.argwhere(l == i).mean(0) - hub)).round(2).tolist()) for i in range(1, k + 1) if (l == i).sum() >= 20])
