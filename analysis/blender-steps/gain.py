"""Remesh's first cut, scored by what the order tells about the place (see CHECKS).   nice PYTHON -B analysis/blender-steps/gain.py WORK > analysis/blender-steps/gain.txt"""
import sys, numpy as np, numba as nb; from scipy.spatial.transform import Rotation as Ro
SG = .37
@nb.njit
def path(q, sg):
    n = len(q); T = np.full(9, 1e18); T[0] = 0; B = np.zeros((n, 9), np.int8); C = np.empty((n, 9)); m = np.zeros(9)
    for i in range(n):
        for b in range(8):
            c = 0.
            for a in range(3):
                x = q[i, a] if (b >> (2 - a)) & 1 else -q[i, a]
                if x < 0: c += (x / sg) ** 2
            C[i, b] = min(c, 9.) / 2; m[b] += np.exp(-C[i, b])
        C[i, 8] = min(min(q[i, 0] ** 2, q[i, 1] ** 2, q[i, 2] ** 2) / sg ** 2, 9.) / 2; m[8] += np.exp(-C[i, 8])
    for i in range(n):
        k = 0; U = np.empty(9)
        for b in range(9):
            if T[b] < T[k]: k = b
            U[b] = T[k] + C[i, b] + np.log(max(m[b] / n, .002)); B[i, b] = k
        T[:] = U
    b = 0
    for k in range(9):
        if T[k] < T[b]: b = k
    c = T[b]; e = np.zeros(9, np.int64)
    for i in range(n - 1, -1, -1): e[b] += 1; b = B[i, b]
    return -c / n, e
def fit(m, starts, seed=0, sub=8, keep=16, it=300):
    r = np.random.default_rng(seed); q = m[::sub]; c0 = q.mean(0); f = lambda R, c: path((q - c) @ R, SG)[0]; C = []
    for R in Ro.random(starts, random_state=seed).as_matrix(): c = c0 + r.normal(0, .4, 3); C.append((f(R, c), R, c))
    C.sort(key=lambda x: -x[0]); o = []
    for v, R, c in C[:keep]:
        w = 1.
        for k in range(it):
            R2, c2 = R @ Ro.from_rotvec(r.normal(0, .15 * w, 3)).as_matrix(), c + r.normal(0, .25 * w, 3); u = f(R2, c2)
            if u > v: v, R, c = u, R2, c2; w = min(w * 1.3, 1.5)
            else: w = max(w * .97, .02)
        o.append((v, R, c))
    o.sort(key=lambda x: -x[0]); v, R, c = o[0]; v, e = path((m - c) @ R, SG); return v, e, R, c, [round(float(x[0]), 2) for x in o[:6]]
if __name__ == "__main__":
    S = sys.argv[1]; Z = np.load(S + "/parts.npz"); r = np.random.default_rng(3); np.set_printoptions(precision=2, suppress=True, linewidth=170); out = {}
    for nm in ("rest", "lump", "d3", "half", "d4"):
        m = Z[nm].mean((0, 2))
        for lab, x in ((nm, m), (nm + " backwards", m[::-1])): v, e, R, c, o = fit(x, 6000); print(f"{lab}: gain {v:.2f}, stretches {e.tolist()}, best six {o}, middle {c}, mean place {m.mean(0)}", flush=True); out |= {lab + "R": R, lab + "c": c}
        sh = []
        for s in range(3): p = np.array_split(np.arange(len(m)), 32); r.shuffle(p); sh.append(round(float(fit(m[np.concatenate(p)], 1500, s + 1)[0]), 2))
        print("    shuffled in 32:", sh, flush=True)
    np.savez(S + "/gain.npz", **out)
