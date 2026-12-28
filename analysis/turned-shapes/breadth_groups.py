"""BREADTH: puts each saved frame back at its place in the list of points (85 points, 17 groups of five, were squeezed into 90 frames; 10 dropped, then 15 repeated).
The ten gaps are found by search on BREADTH 1 and then used unchanged on BREADTH 0.  Dropped points are left empty (nan).
nice PYTHON -B analysis/turned-shapes/breadth_groups.py > analysis/turned-shapes/breadth_groups.txt"""
import sys; sys.path.insert(0, "analysis/turned-shapes"); from common import *
R = [3, 9, 14, 19, 30, 32, 35, 46, 51, 56, 67, 72, 83, 85, 88]; keep = np.array([f for f in range(90) if f - 1 not in R]); assert len(keep) == 75
def kept(P): k = len(P) // 90; return P[:k * 90].reshape(k, 90, 3)[:, keep]
def search(Q):
    q = Q.reshape(-1, 3); E = np.zeros((75, 9))
    for L in range(1, 9): e = np.linalg.norm(q[L:] - q[:-L], axis=1) < 1.8; n = len(e) // 75; E[:, L] = e[:n * 75].reshape(n, 75).mean(0)
    E -= .2                                                     # a wanted pair that does not agree counts against
    J, LL = np.meshgrid(np.arange(75), np.arange(1, 9), indexing="ij"); EE = E[:, 1:]
    def score(gap, off):                                        # gap: how many points are skipped before each kept one
        i = np.arange(75) + np.cumsum(gap) + off; a = i[J]; nx = J + LL; b = i[nx % 75] + 85 * (nx // 75); w = (a % 5 == 0) & (b == a + 4) | (a % 5 == 1) & (b == a + 2) | (a % 5 == 3) & (b == a + 4); return EE[w].sum()
    best = (-9,)
    for seed in range(40):
        g = np.zeros(75, int); r = np.random.default_rng(seed); g[r.choice(75, 10, replace=False)] = 1
        for off in range(5):
            h = g.copy(); s = score(h, off); go = True
            while go:
                go = False
                for a in np.flatnonzero(h):
                    if not h[a]: continue
                    for b in range(75):
                        if h[b]: continue
                        h[a], h[b] = 0, 1; t = score(h, off)
                        if t > s + 1e-9: s, go, a = t, True, b
                        else: h[a], h[b] = 1, 0
            if s > best[0]: best = (s, h.copy(), off)
    return best
def put(Q, gap, off):
    k = len(Q); G = np.full(((k + 2) * 85, 3), np.nan, np.float32); i = np.arange(75) + np.cumsum(gap) + off; G[(np.arange(k)[:, None] * 85 + i).ravel()] = Q.reshape(-1, 3); return G.reshape(-1, 5, 3)
D = lambda a, b: np.linalg.norm(a - b, axis=1)
if __name__ == "__main__":
    s, gap, off = search(kept(raw("series/breadth-1"))); print("score %.2f; points skipped before kept points" % s, np.flatnonzero(gap).tolist(), "first corner", off)
    for v in (0, 1):
        G = put(kept(raw(f"series/breadth-{v}")), gap, off); np.save(f"{TMP}/breadth-{v}-groups.npy", G); f = lambda a, b: "%.3f" % np.nanmean(np.where(np.isnan(a[:, 0] + b[:, 0]), np.nan, D(a, b) < 1.8)); print(f"BREADTH {v}: groups {len(G)}, points kept per corner", (~np.isnan(G[:, :, 0])).mean(0).round(2).tolist())
        print("  share of pairs in the same place (under 1.8 levels):", {f"{i+1}-{j+1}": f(G[:, i], G[:, j]) for i in range(5) for j in range(i + 1, 5)}); print("  with the next group:", {f"{i+1}-next {j+1}": f(G[:-1, i], G[1:, j]) for i in range(5) for j in range(5)})
        H = G[~np.isnan(G).any((1, 2))]; print("  from the middle, whole groups:", *[H[len(H) // 2 + i].astype(int).tolist() for i in range(10)], sep="\n    ")
