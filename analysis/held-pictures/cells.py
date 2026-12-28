"""python -B cells.py > cells.txt : change 6 of CHECKS.txt, a and b. Needs delock-states.npz. Writes SCRATCH/cells.npz."""
from lib import *
from scipy.ndimage import binary_dilation as bd, shift as sh
from scipy.sparse import coo_matrix, vstack, identity
from scipy.sparse.linalg import lsqr
Z = np.load(S / "delock-states.npz"); A, C, free4 = Z["A"].astype(np.float32), Z["C"].astype(np.float32), Z["free"]; N = len(A); free2 = ~bd((A.min(3) > 110).any(0), np.ones((5, 5)))
def like(x, y): x = x - x.mean(); y = y - y.mean(); return float((x * y).sum() / np.sqrt((x * x).sum() * (y * y).sum()))
print("a) constant step")
for tag, X in (("copy in use", A), ("reupload", C)):
    g = X.mean(3); g = (g - g.mean(0)) * free4
    for part, ax, idx in (("sideways", 1, range(0, 52)), ("down", 0, range(51, 87))):
        idx = list(idx); V = np.arange(2.6, 3.151, .005); sc = []
        for v in V:
            t = []
            for k in (1, 3, 6):
                d = [0, 0]; d[ax] = v * k; M = sh(free4.astype(float), d, order=1) > .99; M &= free4
                for i in idx[:-k:3]: y = sh(g[i], d, order=1); t.append(like(y[M], g[i + k][M]))
            sc.append(np.mean(t))
        j = int(np.argmax(sc)); print(f"  {tag}, {part}: best step {V[j]:.3f} pixels, likeness {sc[j]:.3f}; at 2.857: {np.interp(2.857, V, sc):.3f}; at 2.6 and 3.15: {sc[0]:.3f}, {sc[-1]:.3f}")
def solve(X, use, v, w, px, py, still=True, lam=.05):
    """cells of width w; state i is moved by v a step; px, py = phase of the cell walls. Returns the prediction for any state."""
    yy, xx = np.nonzero(free2); n = len(yy); pos = lambda i: (min(i, 51) * v, max(i - 51, 0) * v); base = 60
    def cell(i): dx, dy = pos(i); return np.floor((yy - dy + py) / w).astype(int) + base, np.floor((xx - dx + px) / w).astype(int) + 90
    W = 160; R, K, Y = [], [], []; ii = np.arange(n)
    for t, i in enumerate(use): cy, cx = cell(i); R += [t * n + ii, t * n + ii]; K += [yy * 100 + xx, 10000 + cy * W + cx]; Y.append(X[i][yy, xx])
    R, K, Y = np.concatenate(R), np.concatenate(K), np.concatenate(Y); val = np.ones(len(R), np.float32); val[K < 10000] = float(still); M = coo_matrix((val, (R, K)), (len(use) * n, 10000 + W * W)).tocsr(); cnt = np.asarray(M.sum(0)).ravel(); mu = Y.mean(0)
    J = vstack([M, lam ** .5 * identity(M.shape[1], format="csr")]).tocsr(); s = np.stack([lsqr(J, np.r_[Y[:, c] - mu[c], np.zeros(M.shape[1])], iter_lim=60)[0] for c in range(Y.shape[1])], 1)
    def pred(i): cy, cx = cell(i); k = 10000 + cy * W + cx; return mu + s[yy * 100 + xx] + s[k], cnt[k] > 0
    return pred, (yy, xx), s, cnt, mu
def score(X, v, w, px, py):
    out = np.arange(N) % 5 == 2; pred, (yy, xx), *_ = solve(X, np.flatnonzero(~out), v, w, px, py); l = []
    for i in np.flatnonzero(out): p, ok = pred(i); l.append(like(p[ok], X[i][yy, xx][ok]))
    return float(np.median(l))
if __name__ == "__main__":
    v = 2.89; res = {}
    for tag, X in (("copy in use", A), ("reupload", C)):
        G = X.mean(3, keepdims=True); r = {}
        for w in np.arange(2.6, 3.201, .02).round(2):
            b = max((score(G, v, w, a * w / 4, c * w / 4), a * 2, c * 2) for a in range(4) for c in range(4)); r[w] = max([b] + [(score(G, v, w, x * w / 8, y * w / 8), x, y) for x in (b[1] - 1, b[1], b[1] + 1) for y in (b[2] - 1, b[2], b[2] + 1)])
        res[tag] = r; print("b)", tag, "width: likeness of left-out states, phase in eighths of a cell"); print("  ", "; ".join(f"{w:.2f}: {z[0]:.3f} ({z[1]},{z[2]})" for w, z in r.items()), flush=True)
    w = max(res["copy in use"], key=lambda q: res["copy in use"][q][0]); _, x, y = res["copy in use"][w]; w = float(w); px, py = x * w / 8, y * w / 8
    print("best", w, "in colour:", round(score(A, v, w, px, py), 3), "; reupload:", round(score(C, v, w, px, py), 3)); a_ = solve(A, range(N), v, w, px, py); c_ = solve(C, range(N), v, w, px, py)
    np.savez(S / "cells.npz", cells=a_[2][10000:].reshape(160, 160, 3), cnt=a_[3][10000:].reshape(160, 160), still=a_[2][:10000].reshape(100, 100, 3), cells2=c_[2][10000:].reshape(160, 160, 3), still2=c_[2][:10000].reshape(100, 100, 3), mu=a_[4], free=free2, par=(v, w, px, py))
