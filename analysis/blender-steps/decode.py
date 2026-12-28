"""STEM's ball laid on Remesh's grid, one rising path.   nice PYTHON -B analysis/blender-steps/decode.py WORK > analysis/blender-steps/decode.txt"""
import sys, time, numpy as np, numba as nb; sys.path.insert(0, "analysis/remesh-order"); import rule; from scipy.spatial.transform import Rotation as Ro
SG = .36
@nb.njit
def lay(q, R, sg, rad, out):
    """q in grid boxes; sg noise in boxes; returns total cost, edge of each face (-1 left out)"""
    n = R.shape[1]; N = len(q); T = 3 * n ** 3 + 2; tv = np.zeros(T); ti = np.full(T, -1, np.int64); M = int(3 * (2 * rad + 2) ** 3); cap = 1 << 16; ce = np.empty(cap, np.int32); cp = np.empty(cap, np.int64); cg = np.empty(cap, np.int32); u = 0
    ks = np.empty(M, np.int64); vs = np.empty(M); es = np.empty(M, np.int32); bv = np.empty(M); bp = np.empty(M, np.int64); r2 = min(rad * rad, out * sg * sg)
    for i in range(N):
        c = 0
        for d in range(3):
            o0 = q[i, 0] - (.5 if d == 0 else 0.); o1 = q[i, 1] - (.5 if d == 1 else 0.); o2 = q[i, 2] - (.5 if d == 2 else 0.)
            for x in range(max(0, int(np.ceil(o0 - rad))), min(n - 1, int(np.floor(o0 + rad))) + 1):
                for y in range(max(0, int(np.ceil(o1 - rad))), min(n - 1, int(np.floor(o1 + rad))) + 1):
                    for z in range(max(0, int(np.ceil(o2 - rad))), min(n - 1, int(np.floor(o2 + rad))) + 1):
                        k = R[d, x, y, z]; e = (o0 - x) ** 2 + (o1 - y) ** 2 + (o2 - z) ** 2
                        if k < 0 or e >= r2: continue
                        ks[c] = k; vs[c] = out - e / (sg * sg); es[c] = ((d * n + x) * n + y) * n + z; c += 1
        for j in range(c):
            b = 0.; p = -1; k = ks[j]
            while k > 0:
                if tv[k] > b: b = tv[k]; p = ti[k]
                k -= k & -k
            bv[j] = b + vs[j]; bp[j] = p
        for j in range(c):
            k = ks[j] + 1; new = False
            if tv[k] < bv[j]:
                if u >= cap: ce = np.concatenate((ce, np.empty(cap, np.int32))); cp = np.concatenate((cp, np.empty(cap, np.int64))); cg = np.concatenate((cg, np.empty(cap, np.int32))); cap *= 2
                ce[u] = es[j]; cp[u] = bp[j]; cg[u] = i
                while k < T:
                    if tv[k] < bv[j]: tv[k] = bv[j]; ti[k] = u
                    k += k & -k
                u += 1
    res = np.full(N, -1, np.int64); b = 0.; p = -1; k = T - 1
    while k > 0:
        if tv[k] > b: b = tv[k]; p = ti[k]
        k -= k & -k
    while p >= 0: res[cg[p]] = ce[p]; p = cp[p]
    return N * out - b, res
def grid(m, R, c, L, D): return ((m - c) @ R / L + .5) * 2 ** D
def cost(m, w, R, c, L, D, T, full=False):
    q = grid(m, R, c, L, D); s = SG / L * 2 ** D; v, e = lay(q[w], T, s, min(3 * s, 9.), 9.); return (v / len(w), e) if full else v / len(w)
def fit(m, w, R, c, L, D, T, it=150, seed=0):
    r = np.random.default_rng(seed); v = cost(m, w, R, c, L, D, T); s = 1.
    for k in range(it):
        x = R @ Ro.from_rotvec(r.normal(0, .02 * s, 3)).as_matrix(), c + r.normal(0, .05 * s, 3), L * np.exp(r.normal(0, .02 * s)); u = cost(m, w, *x, D, T)
        if u < v: v = u; R, c, L = x; s = min(s * 1.3, 2)
        else: s = max(s * .95, .05)
    return v, R, c, L
if __name__ == "__main__":
    S = sys.argv[1]; Z = np.load(S + "/parts.npz"); F = np.load(S + "/frame.npz"); m = Z["rest"].mean((0, 2)); n = len(m); b = np.arange(n) // 250; tr = np.flatnonzero(b % 8 == 0); te = np.flatnonzero(b % 8 == 4); r = np.random.default_rng(1); sh = np.lexsort((r.random(n), np.arange(n) // 64)); out = {}
    for D in map(int, sys.argv[2].split(",")):
        T = rule.remesh(D); t = time.time(); v, R, c, L = min((fit(m, tr, F["restR"], F["restc"], L0, D, T, 60) for L0 in (6.0, 6.8, 7.6)), key=lambda x: x[0]); v, R, c, L = fit(m, tr, R, c, L, D, T, 100)
        print(f"depth {D}: fit {v:.3f}, test {cost(m, te, R, c, L, D, T):.3f}, shuffled in 64 {cost(m[sh], te, R, c, L, D, T):.3f}; side of the cube {L:.2f} levels, a box {L / 2 ** D:.3f}; {time.time() - t:.0f} s", flush=True); out |= {f"R{D}": R, f"c{D}": c, f"L{D}": L}
        np.savez(S + "/decode.npz", **out)
