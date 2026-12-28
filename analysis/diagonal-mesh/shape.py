"""Tests 1, 2 and 3 of CHECKS.txt.   WORK=... nice PYTHON -B analysis/diagonal-mesh/shape.py NAME..."""
import sys, numpy as np; sys.path.insert(0, "analysis/diagonal-order"); from data import load, L; from scipy.spatial import cKDTree
np.set_printoptions(precision=2, suppress=True, linewidth=200)
def height(T): s = np.stack([L(T[:, i] - T[:, (i + 1) % 3]) for i in range(3)], 1); return L(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])) / s.max(1).clip(1e-9), s
def angles(T): o = []; [o.append(np.degrees(np.arccos((((T[:, (i + 1) % 3] - T[:, i]) * (T[:, (i + 2) % 3] - T[:, i])).sum(1) / (L(T[:, (i + 1) % 3] - T[:, i]) * L(T[:, (i + 2) % 3] - T[:, i])).clip(1e-9)).clip(-1, 1)))) for i in range(3)]; return np.stack(o, 1)
def meet(T, t, ks, least=4.):
    h, s = height(T); ok = s.min(1) > 1.5; O = np.zeros((3, 3)); S = O.copy()
    for k in ks:
        a, b = np.arange(len(T) - k), np.arange(k, len(T)); g = ok[a] & ok[b]; a, b = a[g], b[g]
        for i in range(3):
            for j in range(3):
                p, q, u, v = T[a, i], T[a, (i + 1) % 3], T[b, j], T[b, (j + 1) % 3]; w = (s[a, i] >= least) & (s[b, j] >= least); O[i, j] += (w & (L(p - v) <= t) & (L(q - u) <= t)).sum(); S[i, j] += (w & (L(p - u) <= t) & (L(q - v) <= t)).sum()
    return O, S
def fourth(T, least=2., win=60):
    h, _ = height(T); g = np.where(h > least)[0]; r = np.full((len(g), 3), np.nan); z = np.random.default_rng(0)
    for n, i in enumerate(g):
        a, b = max(0, i - win), min(len(T), i + win + 1); P = np.delete(T[a:b], i - a, 0).reshape(-1, 3); m = T[i].sum(0)
        for c in range(3): r[n, c] = L(P - (m - 2 * T[i, c])).min()
    return r
def run(name, T):
    h, s = height(T); an = angles(T); print(f"\n{name}: {len(T)} groups; sides AB BC CA median {np.median(s, 0)}, 90th {np.percentile(s, 90, 0)}")
    for m in (2, 3, 4):
        g = h >= m
        if g.sum() < 20: print(f"  1. height {m}: only {g.sum()} groups"); continue
        print(f"  1. height {m}: {g.sum()} groups; angle 90 +- 15 at A B C {(np.abs(an[g] - 90) <= 15).mean(0)}; longest side AB BC CA {np.bincount(s[g].argmax(1), minlength=3) / g.sum()}; middle angles {np.median(an[g], 0)}; shorter side by longer of the two at A B C {np.array([np.median(np.minimum(s[g, i], s[g, i - 1]) / np.maximum(s[g, i], s[g, i - 1])) for i in range(3)])}")
    for t in (1., 1.5, 2.):
        O, S = meet(T, t, range(1, 61)); C, D = meet(T, t, range(200, 1000, 10)); f = 60 / 80; print(f"  2. within {t}: opposite {O.astype(int).tolist()} sum {int(O.sum())} | same way {S.astype(int).tolist()} sum {int(S.sum())} | by chance {C.sum()*f:.0f}, {D.sum()*f:.0f}")
    r = fourth(T); w = np.bincount(r.argmin(1), minlength=3) / len(r); print(f"  3. {len(r)} groups: fourth corner by A B C nearest to a sent corner in {w}; median distance {np.median(r, 0)}; within 1.5 levels {(r < 1.5).mean(0)}", flush=True)
if __name__ == "__main__":
    for n in sys.argv[1:]:
        T = np.load(__import__("os").environ["WORK"] + "/" + n + ".npy")[:14700] if n[:4] == "made" else load(n); run(n, T)
        if n == "diagonal":
            P = T.reshape(-1, 3); run("  counted from frame 1", P[1:-2].reshape(-1, 3, 3)); run("  counted from frame 2", P[2:-1].reshape(-1, 3, 3)); r = np.random.default_rng(1); X = T.copy()
            nb = cKDTree(T[:, 0]).query_ball_point(T[:, 0], 6.); X[:, 1:] = np.stack([T[r.choice(x), 1:] - 0 for x in nb]); run("  corners B, C from a group of like A", X)
