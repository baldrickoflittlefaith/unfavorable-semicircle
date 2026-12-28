"""FOND as a list of squares from Remesh: the test of the sixes and of the order. Marks in CHECKS.txt. Own code; the idea (directions, six halvings) is mnat's, 25 December 2026.
Run: python3 fond_order.py      needs numpy, scipy, numba"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import sys, pathlib, itertools, numpy as np, numba as nb
from scipy.optimize import minimize
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "remesh-order"))
from rule import remesh, morton
from fond_load import colours
c = colours(); ok = (c >= 12).all(1); u = np.where(ok[:, None], c / np.linalg.norm(c, axis=1, keepdims=True).clip(1e-9), np.nan)
print("colours with all three numbers of 12 or more:", ok.sum(), "of", len(c))

def angle(a, b): return np.degrees(np.arccos(np.clip((a * b).sum(-1), -1, 1)))
print("\nmedian angle in degrees between neighbours in a group of six, by the start of the groups (steps 1-2, 2-3, 3-4, 4-5, 5-6, 6-1), FOND 4 to 7")
v = u[22800:]
for s in range(6):
    g = v[s:s + (len(v) - s) // 6 * 6].reshape(-1, 6, 3); print("  start", s, [round(float(np.nanmedian(angle(g[:, i], g[:, (i + 1) % 6]))), 2) for i in range(6)])

g = u.reshape(-1, 6, 3); a = np.nanmean(np.stack([g[:, 0], g[:, 5]]), 0); d = np.nanmean(np.stack([g[:, 2], g[:, 3]]), 0)
one, two = a + d, g[:, 1] + g[:, 4]                      # the middle of a square, from either diagonal
ray = np.nanmean(np.stack([one, two]), 0); ray /= np.linalg.norm(ray, axis=1, keepdims=True); use = np.isfinite(ray).all(1)
print("\nsquares with a whole diagonal:", use.sum(), "of", len(ray))

@nb.njit
def options(rays, O, n, R, tol):
    """for each ray the ranks and numbers of the grid edges whose middle lies within tol of it, largest rank first"""
    N = len(rays); K = np.full((N, 1200), -1, np.int64); E = np.full((N, 1200), -1, np.int64); L = np.zeros(N, np.int64)
    for i in range(N):
        r = rays[i]; m = int(np.argmax(r)); p, q = (m + 1) % 3, (m + 2) % 3
        for ax in range(3):
            for z in range(n):
                h = z + (.5 if ax == m else 1.) - O[m]          # middle of edge (ax, low): low + 1, and + 1/2 along ax
                if h <= 0: continue
                t = h / r[m]
                fp = O[p] + t * r[p] - (.5 if ax == p else 1.); fq = O[q] + t * r[q] - (.5 if ax == q else 1.)
                for x in range(max(0, int(np.floor(fp))), min(n - 1, int(np.floor(fp)) + 1) + 1):
                    for y in range(max(0, int(np.floor(fq))), min(n - 1, int(np.floor(fq)) + 1) + 1):
                        P = np.zeros(3); lo = np.zeros(3, np.int64); lo[m] = z; lo[p] = x; lo[q] = y
                        for k in range(3): P[k] = lo[k] + (.5 if ax == k else 1.) - O[k]
                        al = (P * r).sum()
                        if al <= 0 or (P * P).sum() - al * al > tol * tol: continue
                        k = GET(R, ax, lo)
                        if k >= 0 and L[i] < 1200: K[i, L[i]] = k; E[i, L[i]] = ((ax * n + lo[0]) * n + lo[1]) * n + lo[2]; L[i] += 1
        o = np.argsort(-K[i, :L[i]]); K[i, :L[i]] = K[i, :L[i]][o]; E[i, :L[i]] = E[i, :L[i]][o]
    return K, E, L
@nb.njit
def GET(R, ax, lo):
    # Remesh numbers an edge by the corner at its low end; the corner of box lo that is shared by four boxes is lo + 1 in the two other directions
    a = [lo[0] + 1, lo[1] + 1, lo[2] + 1]; a[ax] -= 1; n = R.shape[1]
    if a[0] >= n or a[1] >= n or a[2] >= n: return -1
    return R[ax, a[0], a[1], a[2]]
@nb.njit
def chain(K, L, order):
    ends = np.empty(len(order), np.int64); node = np.empty(len(order), np.int64); m = 0; tot = L.sum(); back = np.full(tot, -1, np.int64); who = np.empty(tot, np.int64); at = np.empty(tot, np.int64); u = 0
    for i in order:
        for j in range(L[i]):
            k = K[i, j]; p = np.searchsorted(ends[:m], k); back[u] = node[p - 1] if p else -1; who[u] = i; at[u] = j
            ends[p] = k; node[p] = u; m = max(m, p + 1); u += 1
    out = np.full(len(K), -1, np.int64); q = node[m - 1] if m else -1
    while q >= 0: out[who[q]] = at[q]; q = back[q]
    return m, out
def share(rays, O, R, order=None, tol=.5):
    K, E, L = options(rays, np.asarray(O, float), R.shape[1], R, tol); m, out = chain(K, L, np.arange(len(rays)) if order is None else order); return m / len(rays), out, E, L

if __name__ == "__main__":
    R6 = remesh(6); half = len(ray) // 2; A = ray[:half][use[:half]]; B = ray[half:][use[half:]]
    best = max((share(A, (x, y, z), R6)[0], x, y, z) for x in (0, 1, 2, 3, 4) for y in (0, 1, 2, 3, 4) for z in (0, 1, 2, 3, 4)); print("\norigin fitted on FOND 0 to 3, in boxes; coarse:", best)
    for step in (.5, .25, .1):
        best = max([best] + [(share(A, (best[1] + x, best[2] + y, best[3] + z), R6)[0], best[1] + x, best[2] + y, best[3] + z) for x in (-step, 0, step) for y in (-step, 0, step) for z in (-step, 0, step)])
    O = np.array(best[1:]); print("fine:", best); rng = np.random.default_rng(1)
    print("\nshare of the squares in one rising chain, FOND 4 to 7:", len(B), "squares; mean number of places on a ray:", share(B, O, R6)[3].mean().round(1))
    print("  Remesh, six halvings       %.4f" % share(B, O, R6)[0]); print("  backwards                  %.4f" % share(B[::-1], O, R6)[0]); print("  squares shuffled           %.4f" % share(B, O, R6, rng.permutation(len(B)))[0])
    ax, x, y, z = np.indices(R6.shape); M = morton(x, y, z, 6) * 3 + ax; M[R6 < 0] = -1; print("  plain box order            %.4f" % share(B, O, M)[0])
    for D in (5, 7): print("  %d halvings                 %.4f" % (D, share(B, (O) * 2. ** (D - 6), remesh(D))[0]))
    oth = []
    for p in itertools.permutations(range(3)):
        for s in itertools.product((0, 1), repeat=3):
            if p == (0, 1, 2) and s == (0, 0, 0): continue
            Q = B[:, p]; 
            # turned axis order; a reversed axis reverses the rank table instead of the ray
            T = R6
            for k in range(3):
                if s[k]:
                    T = np.stack([np.roll(np.flip(T[a], k), 0 if a == k else 1, k) for a in range(3)])
            oth.append((share(Q, O[list(p)], T)[0], p, s))
    print("  the best of 47 other arrangements of the axes: %.4f %s %s; next %.4f" % (*max(oth), sorted(oth)[-2][0]))
