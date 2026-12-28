"""Is a stretch listed in the order of halved boxes (Blender's Remesh)?   nice PYTHON -B analysis/stem-blender/halves.py WORK > analysis/stem-blender/halves.txt   (WORK/lumpy.npy from remesh.py)"""
import sys; sys.path.insert(0, "analysis/stem-blender"); from data import *; from scipy.stats import special_ortho_group as so; from scipy.spatial.transform import Rotation as Ro
rng = np.random.default_rng(2); ROT = so.rvs(3, 6000, random_state=rng)
def code(q): b = np.clip(np.floor(q * 8), 0, 7).astype(int); c = 0; 
def score(X, r, c, L, I, J):
    q = np.clip(((X - c) @ r) / L + .5, 0, .9999); b = (q * 8).astype(int); k = np.zeros(len(X), int)
    for t in (2, 1, 0):
        for a in range(3): k = k * 2 + (b[:, a] >> t & 1)
    d = k[J] - k[I]; return (d < 0).sum() / max(1, (d != 0).sum())
def search(X, n=len(ROT)):
    X = X[np.linspace(0, len(X) - 1, min(len(X), 2500)).astype(int)]; N = len(X); I, J = np.sort(rng.integers(0, N, (2, 3000)), 0); k = J > I; I, J = I[k], J[k]
    def box(r): p = X @ r; lo, hi = np.percentile(p, [.5, 99.5], axis=0); return r @ ((lo + hi) / 2), (hi - lo).max()
    S = [];
    for r in ROT[:n]: c, L = box(r); S.append((score(X, r, c, 1.11 * L, I, J), r, c, 1.11 * L, L))
    S.sort(key=lambda s: s[0]); best = []
    for s, r, c, L, e in S[:8]:
        c0 = c; sg = 1.
        for it in range(500):
            sg = .5 ** (it // 125); r2 = r @ Ro.from_rotvec(rng.normal(0, .12 * sg, 3)).as_matrix(); c2 = c + rng.normal(0, .25 * sg, 3); L2 = np.clip(L * (1 + rng.normal(0, .05 * sg)), e, 1.3 * e)
            if np.abs(c2 - c0).max() > .75: continue
            v = score(X, r2, c2, L2, I, J)
            if v <= s: s, r, c, L = v, r2, c2, L2
        best.append((s, r, c, L))
    return min(best, key=lambda b: b[0])
if __name__ == "__main__":
    A = np.nanmean(rounds().mean(2)[:3], 0); T = {"lump, 2183 to 11224": A[2183:11225], "ball, 29330 to the end": A[29330:]}
    for n, X in T.items():
        s = search(X); print(f"{n}: share of pairs in the wrong order {s[0]:.3f}, box side {s[3]:.1f} levels (extent {np.ptp(np.percentile(X @ s[1], [.5, 99.5], axis=0), axis=0).round(1).tolist()})", flush=True); v = []
        for _ in range(6): p = np.array_split(np.arange(len(X)), 16); rng.shuffle(p); v.append(search(X[np.concatenate(p)], 1500)[0])
        print("   cut in 16 and shuffled, 6 times:", np.round(v, 3).tolist(), flush=True)
    Z = np.load(sys.argv[1] + "/lumpy.npy"); Z = Z * (7 / np.ptp(Z, 0).max()) + rng.normal(0, .37, Z.shape); s = search(Z @ ROT[5]); print(f"yes-control, Blender's Remesh of a lumpy ball, {len(Z)} faces, 7 levels wide, noise 0.37 each way: {s[0]:.3f}")
    print(f"no-controls: ball's first part {search(A[25727:28900])[0]:.3f}, disc F {search(A[23551:25599])[0]:.3f}")
