"""Check 4: the smooth surface under the noise, and what the noise is. nice python -B analysis/cullet-shape/smooth.py WORKDIR   (after mesh.py)
The coarse corners are found by least squares: the 3-times-subdivided coarse mesh must pass as near as possible to the corners that were sent."""
import sys, pickle; import numpy as np; from scipy.sparse import coo_matrix, csr_matrix, identity, vstack; from scipy.sparse.linalg import lsqr, splu
W = sys.argv[1]
def cage(M):
    """coarse faces as lists of coarse corner numbers. Corner s of a face is the far corner of grid s; where a face is cut, it gets a corner of its own."""
    G = M["grids"]; faces = []; name = {}; pos = []; same = {}
    for (i, s), (j, t) in M["cutpairs"]:                      # two cut faces side by side share their missing corner
        for a, b in (((i, s), (j, (t + 1) % 4)), ((i, (s + 1) % 4), (j, t))):
            if G[a[0]][a[1]].shape != (5, 5): same[("cut", *max(a, b))] = ("cut", *min(a, b))
    def root(k):
        while k in same: k = same[k]
        return k
    for ip, g in enumerate(G):
        f = []
        for s, a in enumerate(g): k = int(a[-1, -1]) if a.shape == (5, 5) else root(("cut", ip, s)); name.setdefault(k, len(name)); f.append(name[k]); len(pos) < len(name) and pos.append(M["X"][a[-1, -1]])
        faces.append(f)
    return faces, np.array(pos, float)
def subdivide(faces, n, levels=3, smooth=True):
    """matrix from coarse corners to fine ones, and for each coarse face its grids of fine corner numbers. smooth: Catmull-Clark; else each face is only cut in four"""
    def step(polys, n):                          # polys: list of corner lists. Returns matrix and numbers of face, edge points
        ei = {}; ef = []; 
        for i, p in enumerate(polys):
            for a, b in zip(p, p[1:] + p[:1]):
                k = (a, b) if a < b else (b, a)
                if k not in ei: ei[k] = len(ei); ef.append([])
                ef[ei[k]].append(i)
        m = len(polys); R, C, D = [], [], []
        for i, p in enumerate(polys): R += [i] * len(p); C += p; D += [1 / len(p)] * len(p)
        Fp = csr_matrix((D, (R, C)), (m, n)); E = np.array(list(ei)); ne = len(E); r = np.arange(ne); mid = csr_matrix((np.full(2 * ne, .5), (np.r_[r, r], np.r_[E[:, 0], E[:, 1]])), (ne, n)); cnt = np.array([len(x) for x in ef]); inn = cnt == 2
        if not smooth: return vstack([identity(n), mid, Fp]).tocsr(), ei, n, n + ne
        R = [e for e, x in enumerate(ef) if len(x) == 2 for _ in x]; C = [f for x in ef if len(x) == 2 for f in x]; avf = csr_matrix((np.full(len(R), .5), (R, C)), (ne, m)); w = np.where(inn, .5, 1.); Ep = mid.multiply(w[:, None]).tocsr() + avf.multiply(.5).tocsr() @ Fp
        val = np.bincount(E.ravel(), minlength=n); rim = np.zeros(n, bool); rim[E[~inn].ravel()] = True; nf = np.zeros(n)
        R = [v for i, p in enumerate(polys) for v in p]; C = [i for i, p in enumerate(polys) for v in p]; nf = np.bincount(R, minlength=n); vf = csr_matrix((1 / nf[R], (R, C)), (n, m)); ve = csr_matrix((1 / val[E.T.ravel()], (E.T.ravel(), np.r_[r, r])), (n, ne)); d = lambda x: csr_matrix((x, (np.arange(n), np.arange(n))), (n, n)); k = np.maximum(val, 1)
        Vi = d(1 / k) @ vf @ Fp + d(2 / k) @ ve @ mid + d((k - 3) / k); B = E[~inn]; adj = csr_matrix((np.full(2 * len(B), .125), (np.r_[B[:, 0], B[:, 1]], np.r_[B[:, 1], B[:, 0]])), (n, n)); s = np.asarray(adj.sum(1)).ravel(); Vb = adj + d(1 - s)
        return vstack([d((~rim).astype(float)) @ Vi + d(rim.astype(float)) @ Vb, Ep, Fp]).tocsr(), ei, n, n + ne
    S, ei, e0, f0 = step(faces, n); key = lambda a, b: e0 + ei[(a, b) if a < b else (b, a)]
    G = [[np.array([[f0 + i, key(p[s], p[(s + 1) % len(p)])], [key(p[s - 1], p[s]), p[s]]]) for s in range(len(p))] for i, p in enumerate(faces)]; tot = S.shape[0]
    for l in range(levels - 1):
        polys = []; 
        for g in G:
            for a in g: polys += [[int(a[y, x]), int(a[y + 1, x]), int(a[y + 1, x + 1]), int(a[y, x + 1])] for y in range(len(a) - 1) for x in range(len(a) - 1)]
        T, ei, e0, f0 = step(polys, tot); S = T @ S; tot = T.shape[0]; key = lambda a, b: e0 + ei[(a, b) if a < b else (b, a)]; q = 0; H = []
        for g in G:
            h = []
            for a in g:
                m = len(a) - 1; b = np.zeros((2 * m + 1,) * 2, int); b[::2, ::2] = a
                for y in range(m + 1):
                    for x in range(m + 1):
                        if x < m: b[2 * y, 2 * x + 1] = key(int(a[y, x]), int(a[y, x + 1]))
                        if y < m: b[2 * y + 1, 2 * x] = key(int(a[y, x]), int(a[y + 1, x]))
                b[1::2, 1::2] = f0 + q + np.arange(m * m).reshape(m, m); q += m * m; h.append(b)
            H.append(h)
        G = H
    return S.tocsr(), G
def link(M, G, n):
    """fine corner number of the smooth mesh for each corner that was sent"""
    out = np.full(len(M["X"]), -1)
    for g, h in zip(M["grids"], G):
        for a, b in zip(g, h): out[a] = b[:a.shape[0], :a.shape[1]]
    return out
def solve(A, X, start, weight=None):
    N = A.T @ (A if weight is None else A.multiply(weight[:, None]).tocsr()) + 1e-6 * identity(A.shape[1]); Y = X if weight is None else X * weight[:, None]; return splu(N.tocsc()).solve(A.T @ Y + 1e-6 * start)
def normals(P, F):
    q = P[F]; n = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]); v = np.zeros_like(P); [np.add.at(v, F[:, k], n) for k in range(4)]; return v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-12)
def study(X, A, C0, F, part, show=True):
    C = solve(A, X, C0); P = A @ C; r = X - P; n = normals(P, F); al = (r * n).sum(1); e = np.unique(np.sort(np.stack([F, np.roll(F, -1, 1)], -1).reshape(-1, 2), 1), axis=0); return C, P, r, n, al, e
if __name__ == "__main__":
    M = pickle.load(open(W + "/cage.pkl", "rb")); X, F, part = M["X"], M["F"], M["part"]; faces, C0 = cage(M); n = len(C0); print("coarse corners", n, "| coarse faces", len(faces)); own = np.zeros(len(X), int); own[F.ravel()] = np.repeat(part, 4); res = {}
    for nm, sm in (("Catmull-Clark", True), ("each face only cut in four", False)):
        S, G = subdivide(faces, n, 3, sm); A = S[link(M, G, n)]; C, P, r, nn, al, e = res[nm] = study(X, A, C0, F, part); print("%-28s left over, root mean square per coordinate %.3f levels" % (nm, np.sqrt((r ** 2).mean())), "| by part:", np.round([np.sqrt((r[own == p] ** 2).mean()) for p in range(part.max() + 1)], 2).tolist())
        if sm: A1 = A
    A = A1; C, P, r, nn, al, e = res["Catmull-Clark"]; key = lambda m: (al[m] ** 2).sum() / (r[m] ** 2).sum()
    big = [p for p in range(part.max() + 1) if (own == p).sum() > 300]; ok = np.isin(own, big)
    print("share of the squared difference that lies along the surface's normal: %.3f (one third if in all directions)" % key(ok)); rng = np.random.default_rng(4); u = rng.normal(size=nn.shape); u /= np.linalg.norm(u, axis=1, keepdims=True); print("  control, against random directions: %.3f; normals of other corners of the same part: %.3f" % (((r * u).sum(1)[ok] ** 2).sum() / (r[ok] ** 2).sum(), np.mean([((r[own == p] * nn[own == p][rng.permutation((own == p).sum())]).sum(1) ** 2).sum() / (r[own == p] ** 2).sum() for p in big])))
    cor = lambda v, m: np.corrcoef(v[e[m][:, 0]], v[e[m][:, 1]])[0, 1]; m = ok[e[:, 0]]; print("difference along the normal, neighbours: correlation %.3f; two corners drawn at random %.3f" % (cor(al, m), np.corrcoef(al[ok], rng.permutation(al[ok]))[0, 1]))
    z = al[ok]; print("along the normal: spread %.2f, middle %.2f, 1/5/25/50/75/95/99%%: %s; flatness (kurtosis: even spread -1.2, bell 0): %.2f" % (z.std(), z.mean(), np.percentile(z, [1, 5, 25, 50, 75, 95, 99]).round(2).tolist(), ((z - z.mean()) ** 4).mean() / z.var() ** 2 - 3))
    print("part | corners | spread along the normal | across it, per direction | share on the normal | neighbours | flatness")
    for p in big: s = own == p; z = al[s]; ac = (r[s] ** 2).sum(1) - z ** 2; print("%3d | %5d | %.2f | %.2f | %.3f | %.3f | %.2f" % (p, s.sum(), z.std(), np.sqrt(ac.mean() / 2), key(s), cor(al, s[e[:, 0]]), ((z - z.mean()) ** 4).mean() / z.var() ** 2 - 3))
    print("made objects: the smooth surface found, plus known noise, rounded to whole levels, and measured the same way")
    for nm, d in (("along the normal, even spread", nn * rng.uniform(-1, 1, len(X))[:, None] * z.std() * np.sqrt(3)), ("in all directions, even spread", rng.uniform(-1, 1, X.shape) * z.std())): 
        C2, P2, r2, n2, a2, _ = study((P + d).round(), A, C0, F, part); print("  %-32s share on the normal %.3f, neighbours %.3f; smooth surface found again to %.2f levels per coordinate" % (nm, (a2[ok] ** 2).sum() / (r2[ok] ** 2).sum(), np.corrcoef(a2[e[m][:, 0]], a2[e[m][:, 1]])[0, 1], np.sqrt(((P2 - P)[ok] ** 2).mean())))
    pickle.dump(dict(C=C, P=P, r=r, al=al, own=own, faces=faces, normals=nn, A=A), open(W + "/smooth.pkl", "wb"))
