"""Colours of DIAGONAL's frames without the dots, and the edge measure. import only."""
import numpy as np, os; from scipy.spatial import cKDTree
W = os.environ["WORK"]                                    # folder for temporary files
def video(name, n=50):
    """raw yuv420p -> N x 3 mean Y, U, V of the pixels within 3 of the middle value"""
    q = n * n; v = np.memmap(f"{W}/{name}.yuv", np.uint8, "r").reshape(-1, q * 3 // 2); out = np.zeros((len(v), 3))
    for i in range(0, len(v), 2000):
        b = v[i:i + 2000].astype(np.float32)
        for k, p in enumerate((b[:, :q], b[:, q:q * 5 // 4], b[:, q * 5 // 4:])): g = np.abs(p - np.median(p, 1)[:, None]) <= 3; out[i:i + 2000, k] = (p * g).sum(1) / g.sum(1)
    return out
def rgb(c):
    y, u, v = 255 / 219 * (c[..., 0] - 16), c[..., 1] - 128, c[..., 2] - 128
    return np.stack([y + 1.596 * v, y - .392 * u - .813 * v, y + 2.017 * u], -1)
def yuv(p):
    r, g, b = p[..., 0], p[..., 1], p[..., 2]
    return np.stack([16 + .257 * r + .504 * g + .098 * b, 128 - .148 * r - .291 * g + .439 * b, 128 + .439 * r - .368 * g - .071 * b], -1)
def L(x): return np.linalg.norm(x, axis=-1)
def edges(T, tol=1., least=4.):
    """T: threes x 3 corners x (Y, U, V). -> usable edges, share with an opposite partner, share with a same-way partner, opposite pairs / same-way pairs"""
    n = len(T); a = T.reshape(-1, 3); b = T[:, [1, 2, 0]].reshape(-1, 3); g = np.repeat(np.arange(n), 3); k = L(rgb(a) - rgb(b)) >= least; a, b, g = a[k], b[k], g[k]
    F, B = cKDTree(np.hstack([a, b])), np.hstack([b, a])
    def count(q): hit = F.query_ball_point(q, tol, p=np.inf); return np.array([np.sum(g[h] != g[i]) if h else 0 for i, h in enumerate(hit)])
    o, s = count(B), count(np.hstack([a, b])); return len(a), (o > 0).mean(), (s > 0).mean(), o.sum(), s.sum()
def swapped(T, rng, near=6.):
    """NO 3: corner 2 and corner 3 each from another three whose first corner lies within `near` levels"""
    t = cKDTree(rgb(T[:, 0])); h = t.query_ball_point(rgb(T[:, 0]), near); out = T.copy()
    for i, x in enumerate(h): out[i, 1] = T[rng.choice(x), 1]; out[i, 2] = T[rng.choice(x), 2]
    return out
def turned(T, rng): out = T.copy(); k = rng.random(len(T)) < .5; out[k] = T[k][:, ::-1]; return out
