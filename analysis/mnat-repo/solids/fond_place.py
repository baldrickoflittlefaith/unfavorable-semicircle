"""Puts FOND's squares on the grid of Remesh: a chain as in fond_order.py, then rounds in which squares that share a corner must agree on its direction. Writes the places to WORK/fond-place.npz.
Run: python3 fond_place.py WORK"""
from fond_order import *
from numba.typed import Dict
D = 6; n = 64; O = np.array([1.25, 1.5, 1.4]); R = remesh(D)
RING = np.zeros((3, 4, 3), np.int64)                       # the four boxes round an edge, as steps from its low box, once round
for A, (p, q) in enumerate(((1, 2), (2, 0), (0, 1))): RING[A][[1, 2], p] = 1; RING[A][[2, 3], q] = 1
WIND = np.array([[np.roll(np.arange(4), -k) for k in range(4)] + [np.roll(np.arange(4)[::-1], -k) for k in range(4)]])[0]    # eight ways to begin and go round

@nb.njit
def scores(E, L, cor, O, n, RING, WIND, allowed, V, NV, lam):
    """score of every place: how well the four sent directions fit the four boxes (their centres, or the corner already known there)"""
    S = np.full(E.shape, -1e9); W = np.full(E.shape, -1, np.int64)
    for i in range(len(L)):
        for j in range(L[i]):
            e = E[i, j]; ax = e // n**3; lo = np.array([e // n**2 % n, e // n % n, e % n]); 
            err = np.full(8, 0.); kn = 0
            u = np.empty((4, 3)); known = np.zeros(4)
            for k in range(4):
                b = lo + RING[ax, k]; f = (b[0] * n + b[1]) * n + b[2]
                P = b + .5 - O; r = np.sqrt((P * P).sum()); u[k] = P / r
                if NV[f] > 0: known[k] = 1; u[k] = V[f]
                known[k] += 0
            r = np.sqrt(((lo + .5 - O) ** 2).sum()); m = 0
            for w in range(8):
                if not allowed[w]: err[w] = 1e9; continue
                m = 0; t = 0.
                for q in range(4):
                    if np.isnan(cor[i, q, 0]): continue
                    k = WIND[w, q]; dd = ((cor[i, q] - u[k]) ** 2).sum() * r * r; m += 1      # in boxes
                    t += min(dd / .08, 6.) if known[k] else min(dd / .35, 6.)
                err[w] = t / max(m, 1)
            w = int(np.argmin(err)); S[i, j] = 3. - lam * err[w]; W[i, j] = w
    return S, W
@nb.njit
def wchain(K, L, S, T):
    tv = np.zeros(T + 2); ti = np.full(T + 2, -1, np.int64); tot = L.sum(); back = np.full(tot, -1, np.int64); who = np.empty(tot, np.int64); at = np.empty(tot, np.int64); u = 0
    for i in range(len(K)):
        m = L[i]; bv = np.empty(m); bp = np.empty(m, np.int64)
        for j in range(m):
            b = 0.; q = -1; k = K[i, j]                    # ranks below this one
            while k > 0:
                if tv[k] > b: b = tv[k]; q = ti[k]
                k -= k & -k
            bv[j] = b + S[i, j]; bp[j] = q
        for j in range(m):
            if S[i, j] <= 0: continue
            back[u] = bp[j]; who[u] = i; at[u] = j; k = K[i, j] + 1
            while k <= T:
                if tv[k] < bv[j]: tv[k] = bv[j]; ti[k] = u
                k += k & -k
            u += 1
    out = np.full(len(K), -1, np.int64); b = 0.; q = -1; k = T
    while k > 0:
        if tv[k] > b: b = tv[k]; q = ti[k]
        k -= k & -k
    while q >= 0: out[who[q]] = at[q]; q = back[q]
    return out
def vertices(E, out, W, cor):
    w = np.where(out >= 0)[0]; e = E[w, out[w]]; ax = e // n**3; lo = np.stack([e // n**2 % n, e // n % n, e % n], 1); wd = W[w, out[w]]
    box = lo[:, None] + RING[ax[:, None], WIND[wd]]; f = (box[..., 0] * n + box[..., 1]) * n + box[..., 2]
    V = np.zeros((n**3, 3)); N = np.zeros(n**3); ok = np.isfinite(cor[w, :, 0]); np.add.at(V, f[ok], cor[w][ok]); np.add.at(N, f[ok], 1)
    miss = None; q = N > 0; V[q] /= np.linalg.norm(V[q], axis=1, keepdims=True); return w, ax, lo, f, V, N, wd
def run(rays, cor, R, rounds=14, allowed=(1,) * 8, verbose=True):
    K, E, L = options(rays, O, n, R, 1.0); T = 3 * n**3; V = np.zeros((n**3, 3)); NV = np.zeros(n**3)
    for t in range(rounds):
        S, W = scores(E, L, cor, O, n, RING, WIND, np.array(allowed, bool), V, NV, .6 + .05 * t); out = wchain(K, L, S, T); w, ax, lo, f, V, N, wd = vertices(E, out, W, cor)
        NV = (N >= 2).astype(float)                        # known from two squares at least
        if verbose: print("  round", t, "placed", len(w), " windings", np.bincount(wd, minlength=8), " corners on boxes used by 2 squares or more: %.3f" % (N[f] >= 2).mean())
    return w, ax, lo, f, V, N, wd, out
if __name__ == "__main__":
    cor = np.stack([a, g[:, 1], d, g[:, 4]], 1); cor = cor / np.linalg.norm(cor, axis=2, keepdims=True); idx = np.where(use)[0]
    print("first pass, all eight ways round allowed"); r0 = run(ray[use], cor[use], R, 3)
    wd = np.bincount(r0[6], minlength=8); print("the two commonest:", np.argsort(-wd)[:2], wd)
    al = np.zeros(8); al[np.argsort(-wd)[:2]] = 1
    r = run(ray[use], cor[use], R, 14, al); np.savez(sys.argv[1] + "/fond-place.npz", face=idx[r[0]], ax=r[1], lo=r[2], box=r[3], V=r[4], N=r[5], wd=r[6])
    if len(sys.argv) > 2:
        rng = np.random.default_rng(2); print("control: squares shuffled"); run(ray[use][q := rng.permutation(use.sum())], cor[use][q], R, 14, al)
        ax, x, y, z = np.indices(R.shape); M = morton(x, y, z, 6) * 3 + ax; M[R < 0] = -1; print("control: plain box order"); run(ray[use], cor[use], M, 14, al)
