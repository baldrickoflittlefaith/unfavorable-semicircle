"""python -B mosaic.py > mosaic.txt : change 4 of CHECKS.txt. Needs SCRATCH/delock-states.npz from delock.py. Writes SCRATCH/mosaic.npz."""
from lib import *
from scipy.ndimage import binary_dilation as bd
from scipy.sparse import coo_matrix, vstack, identity
from scipy.sparse.linalg import lsqr
Z = np.load(S / "delock-states.npz"); A, C, free4 = Z["A"].astype(np.float32), Z["C"].astype(np.float32), Z["free"]; N = len(A); ever = (A.min(3) > 110).any(0); free2 = ~bd(ever, np.ones((5, 5)))
def like(x, y): x = x - x.mean(); y = y - y.mean(); return float((x * y).sum() / np.sqrt((x * x).sum() * (y * y).sum()))
def step(g, i, j, R):
    o = []
    for dy in range(-R, R + 1):
        for dx in range(-R, R + 1):
            m = free4 & np.roll(free4, (dy, dx), (0, 1)); m[:max(dy, 0)] = 0; m[100 + min(dy, 0):] = 0; m[:, :max(dx, 0)] = 0; m[:, 100 + min(dx, 0):] = 0; o.append((like(np.roll(g[i], (dy, dx), (0, 1))[m], g[j][m]), dy, dx))
    return max(o)[1:]
res = {}
for tag, X in (("copy in use", A), ("reupload", C)):
    g = X.mean(3); g = g - g.mean(0); r = [np.array([step(g, i, i + k, 6 if k < 3 else 10) for i in range(N - k)]) for k in (1, 2, 3)]; res[tag] = r; s1 = r[0]
    print(tag, "steps (down, right)", [tuple(int(z) for z in v) for v in s1]); print("  sum", s1.sum(0), "; two apart agree within 1 pixel:", np.mean([abs(r[1][i] - s1[i:i + 2].sum(0)).max() <= 1 for i in range(N - 2)]).round(2), "; three apart:", np.mean([abs(r[2][i] - s1[i:i + 3].sum(0)).max() <= 1 for i in range(N - 3)]).round(2))
def offsets(r):                                                # least squares over the pairs 1, 2 and 3 apart, rounded
    rows = []; y = []
    for k, s in zip((1, 2, 3), r):
        for i, v in enumerate(s):
            if k > 1 and abs(v - r[0][i:i + k].sum(0)).max() > 2: continue
            q = np.zeros(N); q[i + k] = 1; q[i] = -1; rows.append(q); y.append(v)
    q = np.zeros(N); q[0] = 1; rows.append(q); y.append((0, 0)); return np.linalg.lstsq(np.array(rows), np.array(y, float), rcond=None)[0]
off = offsets(res["copy in use"]); offC = offsets(res["reupload"]); print("places (down, right), copy in use", off.round(1).tolist(), "\nlargest difference to the reupload's", np.abs(off - offC).max().round(2)); o = np.round(off).astype(int)
def solve(X, o, use, free, lam=.05):
    yy, xx = np.nonzero(free); n = len(yy); lo, hi = o.min(0), o.max(0); HH, W = 100 + hi - lo; ii = np.arange(n); still = yy * 100 + xx; R, K, Y = [], [], []
    for t, i in enumerate(use): R.append(np.r_[t * n + ii, t * n + ii]); K.append(np.r_[still, 10000 + (yy - o[i, 0] + hi[0]) * W + (xx - o[i, 1] + hi[1])]); Y.append(X[i][yy, xx])
    R, K, Y = np.concatenate(R), np.concatenate(K), np.concatenate(Y); M = coo_matrix((np.ones(len(R), np.float32), (R, K)), (len(use) * n, 10000 + HH * W)).tocsr(); cnt = np.asarray(M.sum(0)).ravel(); mu = X[use][:, yy, xx].mean((0, 1))
    J = vstack([M, lam ** .5 * identity(M.shape[1], format="csr")]).tocsr(); s = np.stack([lsqr(J, np.r_[Y[:, c] - mu[c], np.zeros(M.shape[1])], iter_lim=80)[0] for c in range(3)], 1)
    return s[:10000].reshape(100, 100, 3), s[10000:].reshape(HH, W, 3), cnt[:10000].reshape(100, 100), cnt[10000:].reshape(HH, W), mu, hi
cut = lambda F, top, p: F[top[0] - p[0]:top[0] - p[0] + 100, top[1] - p[1]:top[1] - p[1] + 100]
def predict(sol, i, o): return sol[4] + sol[0] + cut(sol[1], sol[5], o[i])
out = np.arange(N) % 5 == 2; use = np.flatnonzero(~out); rng = np.random.default_rng(1)
for r, free in ((2, free2), (4, free4)):
    for name, oo in (("steps as found", o), ("steps in reverse", -o), ("still alone", o * 0), ("offsets mixed among the states", rng.permutation(o))):
        sol = solve(A, oo, use, free); seen = lambda i: free & (cut(sol[3], sol[5], oo[i]) >= 1); l, l2 = ([like(predict(sol, i, oo)[seen(i)], X[i][seen(i)]) for i in np.flatnonzero(out)] for X in (A, C))
        if name == "steps as found": base = l
        if name == "still alone": alone = l
        print(f"a) {r} pixels from a line, {name}: likeness of {len(l)} left-out states, median {np.median(l):.3f}, lowest {min(l):.3f}; judged on the other copy, median {np.median(l2):.3f}")
    print("   as found better than still alone in", sum(x > y for x, y in zip(base, alone)), "of", len(base))
al = np.arange(N); a, c = solve(A, o, al, free2), solve(C, o, al, free2); m = (a[3] >= 3); q = a[1][m].std(0)
for k, n in ((1, "sliding"), (0, "still")):
    m = a[2 + k] >= 3; x, y = a[k][m], c[k][m]; f = a[k][::-1, ::-1]; mm = m & m[::-1, ::-1]; h = m & m[:, ::-1]; v = m & m[::-1]
    print(f"b) {n}: size {a[k].shape[:2]}, places seen {m.mean():.2f}; the two copies {like(x, y):.3f}; turned {like(f[mm], c[k][mm]):.3f}, mirrored {like(a[k][:, ::-1][h], c[k][h]):.3f}, upside down {like(a[k][::-1][v], c[k][v]):.3f}; spread {x.std():.1f}")
np.savez(S / "mosaic.npz", still=a[0], slide=a[1], cs=a[2], cl=a[3], still2=c[0], slide2=c[1], mu=a[4], o=o)
