"""E2, E4, E5: every parent face of POINT on its own edge of the grid at depth 5, with the direction its 16 small faces look; closing.   nice PYTHON -B analysis/point-source/surface.py WORK > analysis/point-source/surface.txt"""
import sys, warnings, numpy as np; warnings.simplefilter("ignore"); sys.path.insert(0, "analysis/remesh-order"); import rule
S = sys.argv[1]; Z = np.load(S + "/par5.npz"); R, c, L = Z["R"], Z["c"], float(Z["L"]); T = rule.rule("remesh", 5); n = 32; Q = np.load(S + "/Q.npy"); G = (((Q - c) @ R / L + .5) * n).reshape(-1, 16, 4, 3); N = len(G)
nor = np.nansum(np.cross(G[:, :, 2] - G[:, :, 0], G[:, :, 3] - G[:, :, 1]), 1); nor /= np.linalg.norm(nor, axis=1)[:, None]; mid = np.nanmean(G, (1, 2)); whole = np.isfinite(G).all((1, 2, 3))
def solve(wn=1.5, lim=1.6):
    """best rising chain: gain of a group on an edge = 3 - (distance / 0.3 box)^2 / 8 - wn (1 - |direction along the edge|)"""
    st = []
    for i in np.flatnonzero(whole):
        a = np.stack(np.meshgrid(*[np.arange(-2, 3)] * 3, indexing="ij"), -1).reshape(-1, 3) + np.floor(mid[i]).astype(int)
        for d in range(3):
            p = a + .5 * np.eye(3)[d]; D = np.linalg.norm(p - mid[i], axis=1); k = (D < lim) & (a >= 0).all(1) & (a < n).all(1)
            for x, y in zip(a[k], D[k]):
                rk = T[d, x[0], x[1], x[2]]
                if rk >= 0: st.append((i, rk, 3 - (y / .3) ** 2 / 8 - wn * (1 - abs(nor[i, d])), d, *x))
    st = np.array(st); m = len(st); size = T.max() + 2; tv = np.zeros(size + 1); ti = np.full(size + 1, -1); back = np.full(m, -1); j = 0
    while j < m:
        k = j
        while k < m and st[k, 0] == st[j, 0]: k += 1
        new = []
        for u in range(j, k):
            r = int(st[u, 1]); b, q = 0., -1
            while r > 0:
                if tv[r] > b: b, q = tv[r], ti[r]
                r -= r & -r
            back[u] = q; new.append(b + st[u, 2])
        for u, v in zip(range(j, k), new):
            r = int(st[u, 1]) + 1
            while r <= size:
                if tv[r] < v: tv[r], ti[r] = v, u
                r += r & -r
        j = k
    r, b, q = size, 0., -1
    while r > 0:
        if tv[r] > b: b, q = tv[r], ti[r]
        r -= r & -r
    out = np.full((N, 4), -1)
    while q >= 0: out[int(st[q, 0])] = st[q, 3:7]; q = back[q]
    return out, b
def squares(e):
    """for every grid square (the parent faces' sides are its middle lines): number of faces on its four edges"""
    F = np.zeros((3, n + 1, n + 1, n + 1), int); e = e[e[:, 0] >= 0]; F[tuple(e.T)] = 1; o = {}
    for a, b in ((0, 1), (0, 2), (1, 2)):
        A = np.eye(3, dtype=int); q = F[a] + F[b]; q = q + np.roll(F[a], -1, b) + np.roll(F[b], -1, a); o[a, b] = q
    return F, o
if __name__ == "__main__":
    e, v = solve(); F, o = squares(e); h = sum(np.bincount(x.ravel(), minlength=5) for x in o.values()); print("whole groups", whole.sum(), "placed", (e[:, 0] >= 0).sum(), "; two on one edge:", len(e[e[:, 0] >= 0]) - F.sum(), "; grid squares with 1, 2, 3, 4 faces", h[1:])
    k = e[:, 0] >= 0; sg = np.sign(nor[np.arange(N), e[:, 0].clip(0)]); al = np.abs(nor[np.arange(N), e[:, 0].clip(0)]); print("direction along the edge, tenths", np.quantile(al[k], [0, .01, .05, .1, .25, .5, .9]).round(2))
    d = mid - e[:, 1:] - .5 * np.eye(3)[e[:, 0].clip(0)]; print("miss along", d[k][np.arange(k.sum()), e[k, 0]].std().round(3), "largest", np.abs(d[k]).max(0).round(2))
    a = [np.argwhere(np.isin(x, (1, 3))) for x in o.values()]; bad = np.concatenate([np.c_[np.full(len(x), i), x] for i, x in enumerate(a)]); print("open squares", len(bad)); print(bad[:80].tolist()); np.savez(S + "/surf.npz", e=e, sg=sg, mid=mid, nor=nor, bad=bad); print("last ranks", [int(T[tuple(x)]) for x in e[-6:] if x[0] >= 0], "of", T.max())
