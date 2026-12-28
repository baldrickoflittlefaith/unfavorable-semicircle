"""Simple shapes, and Catmull-Clark subdivision with the list order of Blender 2.78 (CCGSubSurf_legacy.c for places, subsurf_ccg.c for the order). import only."""
import numpy as np
def subdivide(V, F, levels, simple=False, order="ccg"):
    """-> corners of the small faces (n, 4, 3). F: list of faces (any number of corners). Order "ccg": per face, per corner, rows of 2^(levels-1); corner list (x,y) (x,y+1) (x+1,y+1) (x+1,y), x along the inner edge to the middle of edge S."""
    V = np.asarray(V, float); size = 2 ** (levels - 1); Q = [list(f) for f in F]; tag = None; path = []
    for l in range(levels):
        nv = len(V); E = {}; fe = []; eu = []
        if l == 0:
            for f in Q:
                r = []
                for a, b in zip(f, f[1:] + f[:1]):
                    k = (min(a, b), max(a, b)); i = E.setdefault(k, len(E)); r.append(i)
                    if i == len(eu): eu.append(0)
                    eu[i] += 1
                fe.append(r)
            ev = np.array(list(E)); eu = np.array(eu); flat = np.concatenate([np.array(f) for f in Q]); fid = np.repeat(np.arange(len(Q)), [len(f) for f in Q]); fl = np.concatenate([np.array(r) for r in fe]); nf = len(Q)
            nxt = np.concatenate([np.roll(np.arange(len(f)), -1) + o for f, o in zip(Q, np.r_[0, np.cumsum([len(f) for f in Q])[:-1]])]); prv = np.argsort(nxt)
        else:
            q = np.asarray(Q); nf = len(q); flat = q.ravel(); fid = np.repeat(np.arange(nf), 4); a = np.c_[flat, np.roll(q, -1, 1).ravel()]; a.sort(1); key = a[:, 0] * nv + a[:, 1]; u, fl, eu = np.unique(key, return_inverse=True, return_counts=True); fl = fl.ravel(); ev = np.c_[u // nv, u % nv]
            nxt = np.arange(nf * 4).reshape(nf, 4); prv = np.roll(nxt, 1, 1).ravel(); nxt = np.roll(nxt, -1, 1).ravel()
        cnt = np.bincount(fid, minlength=nf); fp = np.stack([np.bincount(fid, V[flat, c], nf) for c in range(3)], 1) / cnt[:, None]
        mid = V[ev].mean(1); ep = mid.copy(); inner = eu == 2; s = np.stack([np.bincount(fl, fp[fid, c], len(ev)) for c in range(3)], 1)
        nV = V.copy()
        if not simple:
            ep[inner] = (V[ev[inner]].sum(1) + s[inner]) / 4; bd = eu == 1; isb = np.zeros(nv, bool); isb[ev[bd].ravel()] = True
            nb = np.zeros((nv, 3)); k = np.zeros(nv); e = ev[bd]
            for a, b in ((0, 1), (1, 0)): np.add.at(nb, e[:, a], V[e[:, b]]); np.add.at(k, e[:, a], 1)
            nV[isb] = V[isb] * .75 + nb[isb] / k[isb, None] * .25
            n = np.bincount(flat, minlength=nv).astype(float); Fm = np.stack([np.bincount(flat, fp[fid, c], nv) for c in range(3)], 1); Em = np.zeros((nv, 3)); m = np.zeros(nv)
            for a in (0, 1): np.add.at(Em, ev[:, a], mid[:, :]); np.add.at(m, ev[:, a], 1)
            i = (~isb) & (n > 0); nV[i] = (Fm[i] / n[i, None] + 2 * Em[i] / m[i, None] + (n[i, None] - 3) * V[i]) / n[i, None]
        NQ = np.c_[nv + fid, nv + nf + fl, flat, nv + nf + fl[prv]]            # middle, middle of edge S, corner, middle of edge S-1
        if l == 0: tag = np.c_[fid, np.arange(len(fid)) - np.r_[0, np.cumsum(cnt)[:-1]][fid]]; uv = np.tile(np.array([[0, 0], [size, 0], [size, size], [0, size]], float), (len(fid), 1, 1))
        else:
            # keep places on the block's net: the child quad j of a parent with corner places uv
            um = uv.mean(1); un = (uv + np.roll(uv, -1, 1)) / 2; up = np.roll(un, 1, 1); uv = np.stack([um[fid], un.reshape(-1, 2), uv.reshape(-1, 2), up.reshape(-1, 2)], 1); tag = tag[fid]
        V = np.concatenate([nV, fp, ep]); Q = NQ
    Q = np.asarray(Q)
    if order == "ccg":
        lo = uv.min(1); lo_i = np.array([np.flatnonzero((uv[k] == lo[k]).all(1))[0] for k in range(len(Q))]); idx = (lo_i[:, None] + np.arange(4)) % 4; Q = np.take_along_axis(Q, idx, 1); uv = np.take_along_axis(uv, idx[..., None], 1)
        w = uv[:, 1, 0] > uv[:, 0, 0]; Q[w] = Q[w][:, [0, 3, 2, 1]]                 # (x,y) (x,y+1) (x+1,y+1) (x+1,y)
        o = np.lexsort((lo[:, 0], lo[:, 1], tag[:, 1], tag[:, 0])); Q = Q[o]
    return V[Q]
PLANE = (np.array([(-1, -1, 0), (1, -1, 0), (-1, 1, 0), (1, 1, 0)], float), [[0, 1, 3, 2]])
# bmo_primitive.c 2.78 cube, from the tables compared with CULLET's part 29
CUBE = (np.array([(-1, -1, -1), (-1, -1, 1), (-1, 1, -1), (-1, 1, 1), (1, -1, -1), (1, -1, 1), (1, 1, -1), (1, 1, 1)], float), [[0, 1, 3, 2], [2, 3, 7, 6], [6, 7, 5, 4], [4, 5, 1, 0], [2, 6, 4, 0], [7, 3, 1, 5]])
