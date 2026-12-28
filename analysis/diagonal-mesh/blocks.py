"""Test 14 of CHECKS.txt.   WORK=... nice PYTHON -B analysis/diagonal-mesh/blocks.py make | run"""
import os, sys, numpy as np, numba as nb; W = os.environ["WORK"]; sys.path[:0] = ["analysis/diagonal-mesh", "analysis/diagonal-shape"]; T4 = np.array([.6, 2.2, 2.2])
if sys.argv[1] == "make":
    import io, contextlib, runpy
    with contextlib.redirect_stdout(io.StringIO()): k = runpy.run_path("analysis/diagonal-mesh/known.py")
    from scipy.spatial import ConvexHull
    u = k["u"][::2]; h = ConvexHull(u); t = h.simplices.copy(); m = np.einsum("ij,ij->i", np.cross(u[t[:, 1]] - u[t[:, 0]], u[t[:, 2]] - u[t[:, 0]]), u[t[:, 0]]) < 0; t[m] = t[m][:, ::-1]; c = k["body"](u[t].mean(1)); at = [dict() for _ in u]
    for f, (a, b, d) in enumerate(t): at[a][b] = (f, d); at[b][d] = (f, a); at[d][a] = (f, b)
    nbr = [list(x) for x in at]; r = np.random.default_rng(6); seen = np.zeros(len(u), bool); st = [0]; order = []
    while st:                                                                    # a walk over the faces
        x = st.pop()
        if seen[x]: continue
        seen[x] = True; order.append(x); st += [y for y in r.permutation(nbr[x]) if not seen[y]]
    first, rest, num = [], [], []
    for x in order:
        s = r.choice(nbr[x]); ring = []; y = s
        while True:
            f, d = at[x][y]; ring.append(f); y = d
            if y == s: break
        tr = [(ring[0], ring[i], ring[i + 1]) for i in range(1, len(ring) - 1)]; tr = [tuple(np.roll(q, r.integers(3))) for q in tr]; first.append(tr[-1]); rest += tr[:-1]; num.append(len(ring))
    # every second point is left out first, so that the number of triangles is that of DIAGONAL
    X = c[np.array(first + rest)]; print("N: faces", len(first), "triangles", len(X)); k["save"]("N", k["size"](X)); np.save(f"{W}/N-corners.npy", num); sys.exit()
@nb.njit
def dp(S):
    """S: faces x groups, score; best rising path. -> total, face of each group"""
    F, n = S.shape; best = np.full(F, -1e18); back = np.zeros((n, F), np.int32); cur = np.empty(F)
    best[:] = S[:, 0]
    for j in range(1, n):
        m = -1e18; a = 0
        for f in range(F):
            if best[f] > m: m = best[f]; a = f
            cur[f] = m + S[f, j]; back[j, f] = a
        best[:] = cur
    f = int(np.argmax(best)); t = best[f]; o = np.zeros(n, np.int32)
    for j in range(n - 1, -1, -1): o[j] = f; f = back[j, f]
    return t, o
@nb.njit
def score(Z, F):
    """middle distance and equal corners in units of the video's error; 0 = far away"""
    n = len(Z) - F; S = np.zeros((F, n), np.float32)
    for f in range(F):
        for j in range(n):
            d = 0.
            for c in range(3): x = (Z[f, 0, c] + Z[f, 1, c] + Z[f, 2, c] - Z[F + j, 0, c] - Z[F + j, 1, c] - Z[F + j, 2, c]) / 3; d += x * x
            if d >= 64.: continue
            e = 0
            for p in range(3):
                for q in range(3):
                    if abs(Z[f, p, 0] - Z[F + j, q, 0]) <= 1. and abs(Z[f, p, 1] - Z[F + j, q, 1]) <= 1. and abs(Z[f, p, 2] - Z[F + j, q, 2]) <= 1.: e += 1; break
            S[f, j] = 1 - np.sqrt(d) / 8 + .5 * min(e, 2)
    return S
def sided(X, a, b):
    """groups a, b (lists): share with a common side the opposite way round"""
    E = (np.abs(X[a][:, :, None] - X[b][:, None]) <= T4).all(-1); return np.any([E[:, i, (j + 1) % 3] & E[:, (i + 1) % 3, j] for i in range(3) for j in range(3)], 0)
def run(n, Fs, true=None):
    X = np.load(f"{W}/yuv-{n}.npy").reshape(-1, 3, 3).astype(np.float32); Z = X / T4.astype(np.float32); r = np.random.default_rng(3); res = {}
    for F in Fs: S = score(Z, F); t, o = dp(S); res[F] = t; 
    b = max(res, key=res.get); print(f"\n{n}: best F {b}, score {res[b]:.0f}; others", {int(F): round(float(v)) for F, v in list(res.items())[::max(1, len(res) // 12)]}, "| F within 0.1% of the best:", [int(min(k)) if k else None for k in [[F for F in res if res[F] > .999 * res[b]]]], "to", max(F for F in res if res[F] > .999 * res[b]))
    S = score(Z, b); t, o = dp(S); m = S.shape[1]; z = [dp(S[:, np.concatenate([q for q in [np.array_split(np.arange(m), m // 64)[i] for i in r.permutation(m // 64)]])])[0] for _ in range(3)]; print(f"   long pass in reversed order {dp(S[:, ::-1])[0]:.0f}, in shuffled runs of 64 {[round(x) for x in z]}; share of the best score a group can have anywhere: {t / S.max(0).sum():.3f}")
    num = np.bincount(o, minlength=b) + 3; print("   corners of a face, 3, 4, 5 ...:", np.bincount(num)[3:20].tolist(), "more:", int((num >= 20).sum()), "mean", round(num.mean(), 2)); j = np.arange(m - 1); w = o[1:] == o[:-1]; q = sided(X, b + j, b + j + 1); print(f"   held out: neighbours in the long pass share a side: inside a face {q[w].mean():.3f} ({w.sum()}), across faces {q[~w].mean():.3f} ({(~w).sum()})")
    if true is not None: k = min(len(true), len(num)); print("   true F", len(true), "| number of corners right", round(float((num[:k] == true[:k]).mean()), 3), "within 1", round(float((np.abs(num[:k] - true[:k]) <= 1).mean()), 3), "| true distribution", np.bincount(true)[3:20].tolist())
    np.save(f"{W}/blocks-{n}.npy", o); return b
if __name__ == "__main__":
    if not os.path.exists(f"{W}/yuv-v-N.npy"): from common import video; np.save(f"{W}/yuv-v-N.npy", video("v-N"))
    N = np.load(f"{W}/N-corners.npy"); run("v-N", range(len(N) - 60, len(N) + 61, 4), N); b = run("diagonal", range(2500, 2701, 5)); run("diagonal", range(b - 8, b + 9))
