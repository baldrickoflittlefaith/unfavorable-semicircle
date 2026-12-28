"""Check 2b: opposite and same-way partners among threes near in the list."""
import numpy as np; from common import *
K = 16; rng = np.random.default_rng(0)
def near(T, tol=1., least=4., K=K):
    a, b = T, T[:, [1, 2, 0]]; use = L(rgb(a) - rgb(b)) >= least; n = len(T); o = np.zeros((n, 3), bool); s = o.copy(); tab = []
    for k in range(1, K + 1):
        eq = lambda x, y: np.abs(x[k:, :, None] - y[:-k, None]).max(-1) <= tol                  # edge of the later three (row) against edge of the earlier (column)
        u = use[k:, :, None] & use[:-k, None]; p, q = eq(a, b) & eq(b, a) & u, eq(a, a) & eq(b, b) & u; tab.append((int(p.sum()), int(q.sum())))
        for m, w in ((p, o), (q, s)): w[k:] |= m.any(2); w[:-k] |= m.any(1)
    return int(use.sum()), o[use].mean(), s[use].mean(), np.array(tab)
def show(name, T):
    for tol in (.5, 1., 2.): m, o, s, t = near(T, tol); print(f"  {name:42s} within {tol}: {m:6d} edges | opposite {o:.3f}, same-way {s:.3f} | pairs {t[:, 0].sum()} : {t[:, 1].sum()} = {t[:, 0].sum() / max(t[:, 1].sum(), 1):.2f}", flush=True)
if __name__ == "__main__":
    c = np.load(f"{W}/colours.npy"); T = c.reshape(-1, 3, 3)
    show("DIAGONAL", T); show("NO 1, from frame 1", c[1:-2].reshape(-1, 3, 3)); show("NO 2, from frame 2", c[2:-1].reshape(-1, 3, 3)); show("NO 3, corners swapped", swapped(T, rng)); show("NO 4, half turned round", turned(T, rng))
    q = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(float); q = yuv(q[:len(q) // 6 * 6].reshape(-1, 6, 3)[:, :3]); show("YES, CULLET, half its triangles", q); show("CULLET, half turned round", turned(q, rng))
    for nm, X in (("DIAGONAL", T), ("CULLET", q)): t = near(X)[3]; print(f"{nm}, by k: opposite {t[:, 0].tolist()}\n{' ' * len(nm)}        same-way {t[:, 1].tolist()}\n   stand out:", [i + 1 for i, (x, y) in enumerate(t) if x - y > 5 * (x + y) ** .5])
