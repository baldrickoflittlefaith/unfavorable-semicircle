"""Are STEM's lump and the rest of its ball listed by Remesh's halved boxes? First cut only: eight boxes one after another, then the faces on the three cuts.
Free: a turn (3 numbers), the middle (3); the ends of the nine stretches are placed by dynamic programming.   nice PYTHON -B analysis/blender-steps/frame.py WORK > analysis/blender-steps/frame.txt  (WORK/parts.npz from avg.py)"""
import sys, numpy as np, numba as nb; from scipy.spatial.transform import Rotation as Ro
S = sys.argv[1]; Z = np.load(S + "/parts.npz"); SG = .37
@nb.njit
def path(q, sg):
    """q: places in the frame. cost of a point in box b: squared distance to the box (in noise units, capped at 9); on a cut: squared distance to the nearest of three planes"""
    n = len(q); C = np.empty(9); T = np.full(9, 1e18); T[0] = 0; B = np.zeros((n, 9), np.int8)
    for i in range(n):
        for b in range(8):
            c = 0.
            for a in range(3):
                x = q[i, a] if (b >> (2 - a)) & 1 else -q[i, a]
                if x < 0: c += (x / sg) ** 2
            C[b] = min(c, 9.)
        C[8] = min(min(q[i, 0] ** 2, q[i, 1] ** 2, q[i, 2] ** 2) / sg ** 2, 9.) + .75
        k = 0
        for b in range(9):
            if T[b] < T[k]: k = b
            T2 = T[k] + C[b]; B[i, b] = k; C[b] = T2
        T[:] = C
    e = np.zeros(9, np.int64); b = 0
    for k in range(9):
        if T[k] < T[b]: b = k
    c = T[b]
    for i in range(n - 1, -1, -1): e[b] += 1; b = B[i, b]
    return c / n, e
def fit(m, starts, sub=6, it=300, seed=0):
    r = np.random.default_rng(seed); q = m[::sub]; c0 = q.mean(0); lim = np.sqrt(m.var(0).sum()); f = lambda R, c: path((q - c) @ R, SG)[0] if np.linalg.norm(c - c0) < lim else 99.; best = []
    for R in Ro.random(starts, random_state=seed).as_matrix(): best.append((f(R, c0), R, c0))
    best.sort(key=lambda x: x[0]); out = []
    for v, R, c in best[:12]:
        w = 1.
        for k in range(it):
            R2, c2 = R @ Ro.from_rotvec(r.normal(0, .15 * w, 3)).as_matrix(), c + r.normal(0, .25 * w, 3); u = f(R2, c2)
            if u < v: v, R, c = u, R2, c2; w = min(w * 1.3, 1.5)
            else: w = max(w * .97, .02)
        out.append((v, R, c))
    out.sort(key=lambda x: x[0]); v, R, c = out[0]; v, e = path((m - c) @ R, SG); return v, R, c, e, [round(float(x[0]), 3) for x in out[:6]]
if __name__ == "__main__":
    r = np.random.default_rng(3); np.set_printoptions(precision=3, suppress=True, linewidth=180); keep = {}
    for nm in ("rest", "lump", "half", "d3"):
        m = Z[nm].mean((0, 2)); ref = np.minimum(9, 0); v, R, c, e, o = fit(m, 3000); print(f"{nm}: {len(m)} faces, cost {v:.3f}; stretches {e.tolist()}; best six {o}; middle {c}", flush=True); keep[nm + "R"], keep[nm + "c"] = R, c
        for s in range(3): p = np.array_split(np.arange(len(m)), 32); r.shuffle(p); v, *_, e, o = fit(m[np.concatenate(p)], 800, seed=s + 1); print(f"   cut in 32 and shuffled: cost {v:.3f}; stretches {e.tolist()}", flush=True)
    np.savez(S + "/frame.npz", **keep)
