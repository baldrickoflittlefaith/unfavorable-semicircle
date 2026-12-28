"""A closed skin over DUAL's points, for shading.  From the project folder: PYTHON -B analysis/dual-page/skin.py     (numpy, scipy)
Raw colours, two frames a point. The order of the points and the triangles are not used. The outside is everything that can be reached from the edge without passing within BARRIER levels of a point; it is then let in to NEAR levels from the points.
The rest is filled, the whole is smoothed by SOFT levels, its limit is drawn as squares on a grid of STEP levels, and the corners are smoothed. Nothing is stretched. No part is left out, however thin."""
import sys, numpy as np; from scipy import ndimage as nd; from scipy.spatial import cKDTree; from scipy.sparse import coo_matrix, diags
def points():
    a = np.concatenate([np.fromfile(f"viewer/composites/series/dual-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(10)]).astype(float); return ((a[::2] + a[1::2]) / 2)[:591361]
def nets(X, org, h):
    """surface through the zero of X: one corner a cell, one square a crossed grid line. X is above zero inside"""
    S = X > 0; s = np.array(X.shape); P = np.zeros(tuple(s - 1) + (3,)); C = np.zeros(tuple(s - 1), int); Q = []
    for a in range(3):
        u, w = (a + 1) % 3, (a + 2) % 3; lo, hi = [slice(None)] * 3, [slice(None)] * 3; lo[a], hi[a] = slice(0, -1), slice(1, None); i = np.argwhere(S[tuple(lo)] != S[tuple(hi)]); j = i.copy(); j[:, a] += 1
        x0, x1 = X[tuple(i.T)], X[tuple(j.T)]; p = i.astype(float); p[:, a] += x0 / (x0 - x1); R = []
        for b in ((0, 0), (-1, 0), (-1, -1), (0, -1)): k = i.copy(); k[:, u] += b[0]; k[:, w] += b[1]; np.add.at(P, tuple(k.T), p); np.add.at(C, tuple(k.T), 1); R.append(np.ravel_multi_index(k.T, tuple(s - 1)))
        R = np.stack(R, 1); f = x0 < 0; R[f] = R[f][:, ::-1]; Q.append(R)
    Q = np.concatenate(Q); i, q = np.unique(Q, return_inverse=True); return (P.reshape(-1, 3)[i] / C.ravel()[i][:, None] + .5) * h + org, q.reshape(-1, 4)
def skin(P, step=1.85, fine=.5, barrier=2.5, near=1., soft=1.5, turns=14):
    org = P.min(0) - 8; n = np.ceil((np.ptp(P, axis=0) + 16) / fine).astype(int); G = np.zeros(n, np.float32); np.add.at(G, tuple(((P - org) / fine).astype(int).T), 1); G = np.minimum(G, 1)
    at = tuple(((P - org) / fine).astype(int).T); D = nd.distance_transform_edt(G == 0) * fine; L, _ = nd.label(D > barrier); out = L == L[0, 0, 0]       # a coarse barrier, without gaps, that the outside cannot pass
    out = nd.binary_dilation(out, iterations=int(round(2.5 * barrier / fine)), mask=D > near); solid = ~out                                                      # the outside then comes back to the points
    solid = nd.binary_erosion(solid, iterations=1)       # the skin stands about this far outside the points
    X = nd.gaussian_filter(solid.astype(np.float32), soft / fine) - .5; m = (np.array(X.shape) * fine / step).astype(int); g = np.stack(np.meshgrid(*[np.arange(k) * step / fine for k in m], indexing="ij")); Y = nd.map_coordinates(X, g, order=1); Y[Y == 0] = 1e-6
    V, F = nets(Y, org, step); V = V - step / 2 + fine / 2; E = np.concatenate([F[:, [i, (i + 1) % 4]] for i in range(4)]); A = coo_matrix((np.ones(2 * len(E)), (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), (len(V),) * 2).tocsr(); A.data[:] = 1; A = diags(1 / np.asarray(A.sum(1)).ravel()) @ A
    for _ in range(turns):       # Taubin's smoothing: a step towards the neighbours, then a slightly larger step back, so that the solid does not shrink
        for w in (.5, -.53): V = V + w * (A @ V - V)
    return V, F, solid.sum() * fine ** 3
if __name__ == "__main__":
    P = points(); print(len(P), "points"); V, F, v = skin(P); print(len(V), "corners", len(F), "squares, volume %.0f" % v)
    d = cKDTree(V).query(np.unique(P, axis=0))[0]; print("point to nearest corner of the skin, levels: 50/90/99/99.9%%, most: %s" % np.quantile(d, [.5, .9, .99, .999, 1]).round(2)); np.savez(sys.argv[1], V=V, F=F) if len(sys.argv) > 1 else 0
