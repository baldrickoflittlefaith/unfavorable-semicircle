"""I1: undo Subdivision Surface (level 2) on a list of 16-fold faces whose full / empty state is known.   nice PYTHON -B analysis/point-source/unsmooth.py WORK > analysis/point-source/unsmooth.txt"""
import sys, resource, numpy as np; resource.setrlimit(resource.RLIMIT_AS, (2_800_000_000,) * 2); sys.path[:0] = ["analysis/point-source"]; import state as st; from scipy.sparse import csr_matrix, coo_matrix; from scipy.sparse.linalg import lsqr; S = sys.argv[1]
def cc(f, nv):
    """one step of Catmull-Clark as a matrix, and the new faces: for corner k of face i: (corner, edge to next, middle, edge from previous)"""
    nf = len(f); e = np.sort(np.stack([f, np.roll(f, -1, 1)], 2).reshape(-1, 2), 1); u, inv, cnt = np.unique(e, axis=0, return_inverse=True, return_counts=True); inv = inv.reshape(nf, 4); ne = len(u); one = np.ones
    Fp = csr_matrix((np.full(nf * 4, .25), (np.repeat(np.arange(nf), 4), f.ravel())), (nf, nv)); EF = csr_matrix((one(nf * 4), (inv.ravel(), np.repeat(np.arange(nf), 4))), (ne, nf)); EV = csr_matrix((one(ne * 2), (np.repeat(np.arange(ne), 2), u.ravel())), (ne, nv)); dg = lambda a: csr_matrix((a, (np.arange(len(a)), np.arange(len(a)))), (len(a),) * 2)
    Ep = dg(1. / (2 + cnt)) @ (EV + EF @ Fp); VF = csr_matrix((one(nf * 4), (f.ravel(), np.repeat(np.arange(nf), 4))), (nv, nf)); n = np.maximum(np.asarray(VF.sum(1)).ravel(), 1); m = np.maximum(np.asarray(EV.sum(0)).ravel(), 1); mid = .5 * EV
    Vp = dg(1. / n) @ (dg(1. / n) @ VF @ Fp + dg(2. / m) @ EV.T @ mid + dg(n - 3.) @ csr_matrix((one(nv), (np.arange(nv),) * 2), (nv, nv)))
    from scipy.sparse import vstack; a, b, c, d = f, nv + inv, np.repeat(nv + ne + np.arange(nf)[:, None], 4, 1), nv + np.roll(inv, 1, 1); return vstack([Vp, Ep, Fp]).tocsr(), np.stack([a, b, c, d], 2).reshape(-1, 4)
def cells(F):
    """the four boxes round each grid edge, in the order the face looks (F: axis, x, y, z, sign)"""
    d = F[:, 0]; a, b = np.eye(3, dtype=int)[(d + 1) % 3], np.eye(3, dtype=int)[(d + 2) % 3]; p = F[:, 1:4]; q = np.stack([p, p - a, p - a - b, p - b], 1); q[F[:, 4] < 0] = q[F[:, 4] < 0][:, ::-1]; return q
def undo(G, F, M, full):
    """G: 16-fold faces in boxes. Which corner comes first is taken from the nearest boxes; the order of the 16 x 4 places is learned from the data themselves"""
    q = cells(F); key = q[..., 0] * 1089 + q[..., 1] * 33 + q[..., 2]; u, f = np.unique(key, return_inverse=True); f = f.reshape(-1, 4); ok = M >= 0; ok[ok] = full[M[ok]]; P = G[M.clip(0)]
    A1, f1 = cc(f, len(u)); A2, f2 = cc(f1, A1.shape[0]); A = A2 @ A1; f2 = f2.reshape(-1, 16, 4); cen = np.stack(np.unravel_index(u, (33,) * 3), 1) + .5; X0 = A @ cen; best = None
    # Blender's order of the 16 faces: found once as the assignment of places for which the plain boxes fit best
    from itertools import product; far = P.mean(2)
    r0 = X0[f2].mean(2); shifts = []
    for r in range(4): shifts.append(np.roll(np.roll(r0.reshape(-1, 4, 4, 3), -r, 1), 0, 2))
    c4 = far.reshape(-1, 4, 4, 3).mean(2); D = np.stack([((c4 - x.mean(2)) ** 2).sum((1, 2)) for x in shifts], 1); rot = np.where(ok, D.argmin(1), 0); share = np.bincount(rot[ok], minlength=4) / ok.sum()
    f3 = np.stack([np.roll(f2[i].reshape(4, 4, 4), -r, 0) for i, r in enumerate(rot)])      # face, corner, 4 small faces, 4 places
    B = P.reshape(-1, 4, 4, 4, 3); perm = np.zeros((4, 4, 2), int)
    for k in range(4):
        for j in range(4):
            c = [((np.nanmean(np.linalg.norm(B[ok][:, k, j] - X0[np.roll(f3[ok][:, k, a], -b, 1)], axis=2))), a, b) for a, b in product(range(4), range(4))]; perm[k, j] = min(c)[1:]
    I = np.stack([np.stack([np.roll(f3[:, k, perm[k, j, 0]], -perm[k, j, 1], 1) for j in range(4)], 1) for k in range(4)], 1); b = B[ok].reshape(-1, 3); a = A[I[ok].ravel()]; w = np.isfinite(b[:, 0]); V = cen.copy()
    for k in range(3): V[:, k] = lsqr(a[w], b[w, k] - (a[w] @ cen)[:, k], damp=.02, iter_lim=400)[0] + cen[:, k]
    left = b[w] - a[w] @ V; return V, f, u, left, perm, share
if __name__ == "__main__":
    Z = np.load(S + "/par5.npz"); R, c, L = Z["R"], Z["c"], float(Z["L"]); K = np.load(S + "/control.npz"); import importlib; sys.argv = [sys.argv[0], S]; import surface as su
    def go(nm, G, full, s):
        w = np.nansum(np.cross(G[:, :, 2] - G[:, :, 0], G[:, :, 3] - G[:, :, 1]), 1); F, M, _ = st.match(s, np.nanmean(G, (1, 2)), w / np.linalg.norm(w, axis=1)[:, None], full); V, f, u, left, perm, share = undo(G, F, M, full); print(f"{nm}: corners {len(V)}, left over {left.std(0).round(3)} boxes, median {np.median(np.linalg.norm(left, axis=1)):.3f}; order of the small faces {perm.tolist()}; first corner {share.round(3)}", flush=True); return V, f, F, u
    for m in "db c".replace(" ", ""):
        lo, hi = K[m + "box"]; G = ((K[m] - (lo + hi) / 2) / ((hi - lo).max() / .9) + .5).reshape(-1, 16, 4, 3) * 32; go("OURS exact " + m, G, np.ones(len(G), bool), np.load(S + f"/known-{'d' if m != 'd' else m}.npy")); 
    Q = np.load(S + "/Q.npy"); G = (((Q - c) @ R / L + .5) * 32).reshape(-1, 16, 4, 3); full = np.isfinite(G).all((1, 2, 3)); V, f, F, u = go("POINT", G, full, np.load(S + "/state.npy")); np.savez(S + "/un.npz", V=V, f=f, F=F, u=u)
