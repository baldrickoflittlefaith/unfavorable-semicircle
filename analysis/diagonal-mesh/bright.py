"""Tests 4, 5, 6 of CHECKS.txt.   WORK=... nice PYTHON -B analysis/diagonal-mesh/bright.py"""
import os, numpy as np; W = os.environ["WORK"]; np.set_printoptions(precision=2, suppress=True, linewidth=220)
T4 = np.array([.6, 2.2, 2.2]); T5 = np.array([1.1, 2.5, 2.5])
def eq(a, b, t): return (np.abs(a - b) <= t).all(-1)
def sides(X, ks=range(1, 61), least=3.):
    s = np.stack([np.abs(X[:, i, 0] - X[:, (i + 1) % 3, 0]) >= least for i in range(3)], 1); O = np.zeros((len(ks), 3, 3), int); S = O.copy()
    for n, k in enumerate(ks):
        a, b = X[:-k], X[k:]; E = eq(a[:, :, None], b[:, None], T4)
        for i in range(3):
            for j in range(3): w = s[:-k, i] & s[k:, j]; O[n, i, j] = (w & E[:, i, (j + 1) % 3] & E[:, (i + 1) % 3, j]).sum(); S[n, i, j] = (w & E[:, i, j] & E[:, (i + 1) % 3, (j + 1) % 3]).sum()
    return O, S
def fourth(X, win=60):
    n = len(X); D = np.stack([X.sum(1) - 2 * X[:, c] for c in range(3)] + [2 * X[:, c] - X[:, (c + e) % 3] for c in range(3) for e in (1, 2)], 1); far = (np.abs(D[:, :, None, 0] - X[:, None, :, 0]).min(2) >= 2); hit = np.zeros(D.shape[:2], bool)
    for k in range(1, win + 1): hit[k:] |= eq(D[k:, :, None], X[:-k, None], T5).any(2); hit[:-k] |= eq(D[:-k, :, None], X[k:, None], T5).any(2)
    return np.array([hit[far[:, c], c].mean() for c in range(9)]), far.sum(0)
def run(n, X, brief=False):
    O, S = sides(X); o, s = O.sum(0), S.sum(0)
    if brief: return o, s
    m = [(np.square(X[:, i, 0] - X[:, (i + 1) % 3, 0])).mean() for i in range(3)]; g = [(np.square(np.clip(np.abs(X[:, i, 0] - X[:, (i + 1) % 3, 0]), 0, 8))).mean() for i in range(3)]
    print(f"\n{n}: 4. opposite {o.tolist()} = {o.sum()} | same way {s.tolist()} = {s.sum()} | less same way, shares {((o - s) / max(1, (o - s).sum())).round(2).tolist()}"); print("      opposite by lag", O.sum((1, 2))[:16].tolist(), "same", S.sum((1, 2))[:16].tolist()); C, D = sides(X, range(200, 1000, 10)); print(f"      by chance {C.sum()*.75:.0f}, {D.sum()*.75:.0f}")
    f, k = fourth(X); print("   5. fourth corner found, by A B C", f[:3], "| mirrored the wrong way", f[3:], "| groups", k[:3]); print("   6. mean square of Y along AB BC CA", np.array(m), "ratio of each to the other two:", np.array([m[i] / (m[i - 1] + m[i - 2]) for i in range(3)]), "steps cut at 8:", np.array([g[i] / (g[i - 1] + g[i - 2]) for i in range(3)]), flush=True); return o, s
if __name__ == "__main__":
    for n in ("v-QA", "v-QB", "v-QC", "v-T", "v-I"): run(n, np.load(f"{W}/yuv-{n}.npy").reshape(-1, 3, 3))
    F = np.load(f"{W}/yuv-diagonal.npy"); X = F.reshape(-1, 3, 3); run("DIAGONAL", X); run("  first half", X[:7350]); run("  second half", X[7350:]); run("  from frame 1", F[1:-2].reshape(-1, 3, 3)); run("  from frame 2", F[2:-1].reshape(-1, 3, 3)); r = np.random.default_rng(2); z = []
    for t in range(20): Y = X.copy(); i = np.arange(len(X)); [Y.__setitem__((slice(None), c), X[np.clip(i + r.integers(-8, 9, len(X)), 0, len(X) - 1), c]) for c in (1, 2)]; o, s = run("", Y, True); z.append((o.sum(), s.sum()))
    print("\n  B and C exchanged between near groups, 20 times: opposite, same way", z)
