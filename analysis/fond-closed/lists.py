"""Closed objects made here, listed in Remesh's order with FOND's own losses, and FOND's list itself (whole, with hidden squares, or shuffled). Writes WORK/NAME/list.npz.
Run: python3 lists.py WORK NAME ...      NAME: practice1-3, planted1-6, planted1-6-cut (10% of the squares left out), fond, fond-hidden, fond-shuffled"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import sys, pathlib, numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "analysis/remesh-order"), str(ROOT / "analysis/mnat-repo/solids")]
from rule import remesh
from fond_load import colours
n = 64; O = np.array([1.25, 1.5, 1.4]); R = remesh(6); NK = int(R.max()) + 1
EDGE = np.empty((NK, 4), np.int64); q = np.argwhere(R >= 0); EDGE[R[tuple(q.T)]] = q       # place in the order -> axis and corner at the low end
RING = np.zeros((3, 4, 3), np.int64)                                                     # as in fond_place.py
for A, (p, q) in enumerate(((1, 2), (2, 0), (0, 1))): RING[A][[1, 2], p] = 1; RING[A][[2, 3], q] = 1
WIND = np.array([[1, 2, 3, 0], [0, 3, 2, 1]])                                            # windings 1 (inside at the low end) and 7 (inside at the high end) of fond_place.py
AX = EDGE[:, 0]; LOW = EDGE[:, 1:].copy(); m = np.arange(NK)
for t in (1, 2): LOW[m, (AX + t) % 3] -= 1                                               # lowest of the four boxes round the edge
BOX = LOW[:, None] + RING[AX]; BOX = (BOX[..., 0] * n + BOX[..., 1]) * n + BOX[..., 2]    # their numbers, in the order of RING
STEP = np.eye(3, dtype=np.int64); END = EDGE[:, 1:] + STEP[AX]
code = lambda p: (p[:, 0] * 65 + p[:, 1]) * 65 + p[:, 2]
LO, HI = code(EDGE[:, 1:]), code(END)                                                    # the two grid corners of every edge, on the 65 x 65 x 65 grid

def turn(rng):
    q, r = np.linalg.qr(rng.normal(size=(3, 3))); return q * np.sign(np.diag(r))
def field(name, rng):
    """a function of places (N x 3, middle 0, size about 1) that is positive inside"""
    T = [turn(rng) for _ in range(8)]; num = int(name[-1]); box = lambda X, h: -np.max(np.abs(X) - np.array(h), 1); ell = lambda X, h: 1 - np.linalg.norm(X / np.array(h), axis=1)
    def arms(X, k, w, t, l):
        v = -9 * np.ones(len(X))
        for i in range(k): Y = X @ T[i]; v = np.maximum(v, box(Y - np.array([l / 2, 0, 0]), (l / 2, w, t)))
        return np.maximum(v, .24 - np.linalg.norm(X, axis=1))
    if name.startswith("practice"):
        return [lambda X: arms(X, 6, .24, .1, 1.), lambda X: ell(X @ T[0], (1, .8, .6)), lambda X: .22 - np.min(np.stack([np.linalg.norm(X - np.array([.7 * np.sin(s), .7 * np.sin(2 * s), .5 * np.cos(3 * s)]), axis=1) for s in np.linspace(0, 2 * np.pi, 60)]), 0)][num - 1]
    W = rng.normal(size=(12, 3)) * 3.; ph = rng.uniform(0, 6.28, 12)
    return [lambda X: .8 + .12 * np.sin(5 * X[:, 0]) * np.sin(6 * X[:, 1] + 1) + .1 * np.sin(7 * X[:, 2]) - np.linalg.norm(X, axis=1),
            lambda X: .3 - np.hypot(np.hypot(*(X @ T[0])[:, :2].T) - .7, (X @ T[0])[:, 2]),
            lambda X: arms(X, 5, .36, .09, 1.),
            lambda X: np.cos(X @ W.T + ph).sum(1) * .12 + .9 - 1.2 * np.linalg.norm(X, axis=1),
            lambda X: np.minimum(box(X @ T[1], (.8, .6, .35)), np.hypot(*((X @ T[1])[:, :2]).T) - .3),
            lambda X: np.maximum(ell(X @ T[2], (.95, .5, .45)), box(X @ T[3], (.9, .9, .06)))][num - 1]
G = np.stack(np.meshgrid(*[np.arange(65.)] * 3, indexing="ij"), -1).reshape(-1, 3)
def solid(name, N=7600):
    """the object at a size at which it has exactly N squares: inside or outside for each grid corner, places of the squares, corner points of the boxes"""
    rng = np.random.default_rng([ord(ch) for ch in name]); f = field(name, rng)
    def make(s, o): v = f((G - 32 - o) / s); v = v.reshape(65, 65, 65); v[[0, 64]] = v[:, [0, 64]] = v[:, :, [0, 64]] = np.minimum(v[[0, 64]].max(), -1e-3); v = v.ravel(); return v, np.where((v[LO] > 0) != (v[HI] > 0))[0]
    for _ in range(400):                                 # a random shift, then the size by halving
        o = rng.uniform(-1, 1, 3); a, b = 8., 31.
        for _ in range(22):
            s = (a + b) / 2; v, k = make(s, o)
            if len(k) == N: break
            a, b = (s, b) if len(k) < N else (a, s)
        if len(k) == N: break
    else: raise SystemExit("no size with this number of squares: " + name)
    t = v[LO[k]] / (v[LO[k]] - v[HI[k]]); P = EDGE[k, 1:] + t[:, None] * STEP[AX[k]]; V = np.zeros((n**3, 3)); c = np.zeros(n**3); b = BOX[k]
    np.add.at(V, b.ravel(), np.repeat(P, 4, 0)); np.add.at(c, b.ravel(), 1); V[c > 0] /= c[c > 0][:, None]
    return v > 0, k, V, (v[LO[k]] <= 0).astype(int), rng, s
def planted(name):
    """45,600 colors: the object's corners, with FOND's lost places, brightness and errors"""
    base = name.replace("-cut", ""); ins, k, V, w, rng, s = solid(base, 7600 if base == name else 8444)
    keep = np.ones(len(k), bool)
    if base != name: keep[rng.permutation(len(k))[:len(k) - 7600]] = False
    truth = k[keep]; w = w[keep]; b = BOX[truth[:, None], np.arange(4)[None]][np.arange(7600)[:, None], WIND[w]]; X = V[b] - O + rng.uniform(-.15, .15, 3); X = X[:, [0, 1, 2, 2, 3, 0]].reshape(-1, 3); X /= np.linalg.norm(X, axis=1, keepdims=True)
    c = colours(); ok = (c >= 12).all(1); u = c / np.linalg.norm(c, axis=1, keepdims=True); g = u.reshape(-1, 6, 3); l = ok.reshape(-1, 6)
    d = np.concatenate([(g[:, i] - g[:, j])[l[:, i] & l[:, j]] for i, j in ((2, 3), (0, 5))]); d = np.linalg.norm(d, axis=1); d = d[d < .05] / np.sqrt(2)
    e = rng.normal(size=X.shape); e -= (e * X).sum(1, keepdims=True) * X; e /= np.linalg.norm(e, axis=1, keepdims=True); Y = X + e * rng.choice(d, len(X))[:, None]; Y /= np.linalg.norm(Y, axis=1, keepdims=True)
    B = np.linalg.norm(c, axis=1); B = np.maximum(B, 12.6 / Y.min(1).clip(.02)); B = np.minimum(B, 255 / Y.max(1)); out = np.where(ok[:, None], np.round(Y * B[:, None]), c)
    return out, dict(truth=truth, wind=w, inside=ins, size=s, V=V)
if __name__ == "__main__":
    W = pathlib.Path(sys.argv[1])
    for name in sys.argv[2:]:
        extra = {}
        if name.startswith("fond"):
            c = colours(); rng = np.random.default_rng(7)
            if name == "fond-hidden": z = np.load(W / "fond-fill.npz"); h = np.sort(rng.permutation(z["face"])[:len(z["face"]) // 10]); c.reshape(-1, 6, 3)[h] = 0; extra = dict(hidden=h)
            if name == "fond-shuffled": p = rng.permutation(7600); c = c.reshape(-1, 6, 3)[p].reshape(-1, 3); extra = dict(order=p)
        else: c, extra = planted(name)
        (W / name).mkdir(exist_ok=True); np.savez(W / name / "list.npz", c=c, **extra); print(name, "usable colors", int((c >= 12).all(1).sum()), {k: float(v) for k, v in extra.items() if np.ndim(v) == 0}, flush=True)
