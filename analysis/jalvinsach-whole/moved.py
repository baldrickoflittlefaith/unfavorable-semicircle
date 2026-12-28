"change 5: are rows 45 to 250 moved too?   PY -B analysis/jalvinsach-whole/moved.py > .../moved.txt"
import sys; sys.path.insert(0, "analysis/jalvinsach-whole")
from put_back2 import *
def back(X, d): return np.stack([[np.roll(X[c, r], -d[r]) for r in range(X.shape[1])] for c in range(X.shape[0])])
def like(X, d, sd=10, al=6, lo=43):
    Y = back(X, d); R = X.shape[1]; W = np.exp(-(np.arange(R)[:, None] - np.arange(R)[None]) ** 2 / 2 / sd ** 2); np.fill_diagonal(W, 0); W[W < .01] = 0; a = X.sum((1, 2)) / X.sum()
    p = np.einsum("rq,cqx->crx", W, gf(Y, al, axis=2, mode="wrap")) + 1.5 * a[:, None, None]; return (Y * np.log(p / p.sum(0)))[:, lo:].sum()
if __name__ == "__main__":
    known = {r: int(s0[r]) for r in range(43)}
    def half(X, nm, seed):
        g = np.random.default_rng(seed); A = g.random((249, 1000)) < .5; e, _ = work2(X * A, known, 10, 6, starts=2); B = X * ~A; z = e.copy(); z[43:] = 0; L0 = like(B, z); L = like(B, e); C = []
        for _ in range(200): q = e.copy(); q[43:] = g.permutation(e[43:]); C.append(like(B, q))
        print(f"{nm}: on the other half of the dots, over no shift: found shifts {L-L0:+.0f}; 200 orders of them at most {max(C)-L0:+.0f}, middle {np.median(C)-L0:+.0f}", flush=True)
    for i in (1, 2, 3): half(X, f"JALVINSACH, division {i}", i)
    P = G(X, (0, 10, 6), mode=("nearest", "nearest", "wrap")); P /= P.sum(0)
    g = np.random.default_rng(9); u = g.random((249, 1000)); half(np.stack([u < P[0], (u >= P[0]) & (u < P[0] + P[1]), u >= P[0] + P[1]]) * use, "planted, rows 45 to 250 not moved", 4)
