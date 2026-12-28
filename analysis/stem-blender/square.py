"""Part 1: STEM's discs against a square subdivided five times, and rivals. WORK holds plane42.npy (order42.py).   nice PYTHON -B analysis/stem-blender/square.py WORK > analysis/stem-blender/square.txt"""
import sys; sys.path.insert(0, "analysis/stem-blender"); from data import *; from shapes import *
rng = np.random.default_rng(1); W = sys.argv[1]
def two(A, B):                                            # best of turn and mirrored turn, one scale: miss (rms, three directions), B on A
    # the model is flat, so a turn already contains the mirror image
    f, d = turn(A, B); q = f(B); return np.sqrt(((q - A) ** 2).sum(1).mean()), q
c = lambda Q: Q.mean(1)
sub = c(subdivide(*PLANE, 5)); flat = c(subdivide(*PLANE, 5, simple=True)); xy = subdivide(*PLANE, 5, simple=True)
def cut(k):                                               # subdivided k times with rounding, the rest without
    Q = subdivide(*PLANE, 5, simple=True); g = 2 ** k; P = subdivide(*PLANE, k) if k else None; G = {tuple(np.round((u + 1) / 2 * g).astype(int)): p for u, p in zip(subdivide(*PLANE, k, simple=True).reshape(-1, 3)[:, :2], P.reshape(-1, 3))}
    t = (Q[..., :2] + 1) / 2 * g; i = np.minimum(np.floor(t.mean(1)).astype(int), g - 1)[:, None]; u = t - i; i = np.broadcast_to(i, t.shape); co = lambda a, b: np.array([G[(x + a, y + b)] for x, y in i.reshape(-1, 2)]).reshape(-1, 4, 3)
    x, y = u[..., :1], u[..., 1:]; return c(co(0, 0) * (1 - x) * (1 - y) + co(1, 0) * x * (1 - y) + co(0, 1) * (1 - x) * y + co(1, 1) * x * y)
def disc(f): return c(f(xy))
def squircle(q): x, y = q[..., 0], q[..., 1]; return np.stack([x * np.sqrt(1 - y * y / 2), y * np.sqrt(1 - x * x / 2), 0 * x], -1)
def coons(q):
    x, y = q[..., 0], q[..., 1]; a = lambda t: t * np.pi / 4; S, C = np.sin, np.cos; B = lambda y: (S(a(x)), -C(a(x))); u, v = (x + 1) / 2, (y + 1) / 2; k = np.sqrt(.5)
    X = (1 - v) * S(a(x)) + v * S(a(x)) + (1 - u) * -C(a(y)) + u * C(a(y)) - x * k; Y = (1 - v) * -C(a(x)) + v * C(a(x)) + (1 - u) * S(a(y)) + u * S(a(y)) - y * k; return np.stack([X, Y, 0 * X], -1)
def rings(q, cap=False):                                  # rings and spokes: a block is a quarter, rows are rings or spokes
    b, y, x = np.meshgrid(np.arange(4), np.arange(16), np.arange(16), indexing="ij"); r = (y + .5) / 16; r = np.sin(r * np.pi / 2) if cap else r; a = np.pi / 2 * (b + (x + .5) / 16); return np.stack([r * np.cos(a), r * np.sin(a), 0 * a], -1).reshape(-1, 3)
def spokes(cap=False): p = rings(None, cap).reshape(4, 16, 16, 3).transpose(0, 2, 1, 3); return p.reshape(-1, 3)
cube = c(subdivide(*CUBE, 5))[:1024]; cube = np.c_[cube[:, 1:], 0 * cube[:, 0]]
def by(q, key): return q[np.lexsort(key)]
def nested(q):                                            # level by level, corner first: order of a generic subdivider, same places
    s = c(flat_n(5)); from_ = {tuple(np.round(p[:2] * 64).astype(int)): i for i, p in enumerate(flat)}; return q[[from_[tuple(np.round(p[:2] * 64).astype(int))] for p in s]]
def flat_n(L):
    F = [np.array([(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)], float)]
    for _ in range(L): F = [np.array([f[j], (f[j] + f[(j + 1) % 4]) / 2, f.mean(0), (f[j] + f[j - 1]) / 2]) for f in F for j in range(4)]
    return np.array(F)
MODELS = {"subdivided square, 2.78 order": sub, "rings, a row is a ring": rings(None), "rings, a row is a spoke": spokes(), "sphere cap, a row is a ring": rings(None, True), "sphere cap, a row is a spoke": spokes(True), "square pressed to a circle": disc(squircle), "circle filled with a grid": disc(coons), "flat square": flat}
for k in range(1, 5): MODELS[f"rounded {k} times, then only cut"] = cut(k)
MODELS["side of a subdivided cube, flattened"] = cube
MODELS["32 rows of 32, places of the subdivided square"] = by(sub, (flat[:, 0], flat[:, 1])); MODELS["level by level order, same places"] = nested(sub)
b4 = np.load(W + "/plane42.npy"); MODELS["Blender 4.2.23 order, run"] = b4
M = rounds().mean(2); D = dict(first=7, A=11226, B=13402, C=15578, D=16986, E=19162, between=21338, F=23514)
def fits(A, a0, a1, B, step=1):
    r = []
    for a in range(a0, a1, step): r.append((two(A[a:a + 1024], B)[0], a))
    return r
AV = np.nanmean(M[:3], 0)
if __name__ == "__main__":
    print("miss = rms distance, levels. noise = of the average of three rounds, same places")
    for k, a in D.items():
        r = fits(AV, max(7, a - 200), a + 1300, sub); m, a_ = min(r); X, s, _ = local(M[:3], a_); near = {d: round(two(X, sub)[0] if d == 0 else two(AV[a_ + d:a_ + d + 1024], sub)[0], 2) for d in (-16, -2, -1, 0, 1, 2, 16) if a_ + d >= 0}
        size = np.sqrt(((X - X.mean(0)) ** 2).sum(1).mean()); m, q = two(X, sub); nn = np.linalg.norm(X[:, None] - q[None], axis=2).argmin(1); nb = np.linalg.norm(flat[nn] - flat, axis=1) < 1.5 / 16
        print(f"\nDISC {k}: best start {a_}, spread {size:.2f}, noise {s:.3f}, MISS {m:.3f} = {m/s:.2f} x noise; other starts {near}; nearest place right {np.mean(nn == np.arange(1024)):.1%}, right or next to it {nb.mean():.1%}")
        for n, B in MODELS.items(): v = two(X, B)[0]; print(f"   {n:48s} {v:.3f}  {v/s:5.2f} x noise  {v/m:5.2f} x the first")
