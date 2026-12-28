"""Each piece decided from the running numbers alone, and from the colors alone.  Used by run.py. Method in CHECKS.txt"""
from common import *; import rule
GROUP = 25
def pairs(C, m):
    """m: middles of the sent squares. Longest chain against the main list alone; returns the place in the list of nothing dropped, or -1"""
    main = np.where(C.kept)[0]; R = np.full(3 * N**3, -1, np.int32); R[C.lin[main]] = np.arange(len(main)); R = R.reshape(3, N, N, N); u = (m - C.org) / C.box; k = np.linspace(0, len(u) - 1000, 20).astype(int); q = np.concatenate([u[a:a + 1000] for a in k]); best = (-1, None)
    for s in itertools.product((-.25, 0, .25), repeat=3): v = rule.chain(q + np.array(s), R, 1., 1, 1)[1]; best = max(best, (v, s))
    o, _ = rule.chain(u + np.array(best[1]), R, 1., 1, 1); r = np.where(o >= 0, main[R.ravel()[o]], -1); return r, best[1]
def groups(C, r):
    """groups of 25 usable pairs: the surplus D, the main number, and how many squares of each piece come before"""
    away = cKDTree(C.X[~C.kept]).query(C.X, distance_upper_bound=2.2)[0] > 2.2; cm = np.cumsum(C.kept) - 1; i = np.where((r >= 0) & away[r])[0]; i = i[:len(i) // GROUP * GROUP]; D = (i - cm[r[i]]).reshape(-1, GROUP); g = r[i].reshape(-1, GROUP); w = ~C.kept
    pl = [np.where(C.piece == p)[0] for p in range(C.n)]; A = np.zeros((len(g), C.n)); lo, hi = g[:, 0], g[:, -1]
    for p, a in enumerate(pl): A[:, p] = np.searchsorted(a, g.ravel()).reshape(g.shape).mean(1)
    return np.median(D, 1), cm[g].mean(1), A, D
def numbers(D, M, A, v, a2, slope=.01, one=None):
    """least squares with the drift; returns x and its standard error, for each piece. Second pair: the error with the piece itself left free (no expectation beforehand)"""
    n, k = A.shape; K = v * np.minimum(M[:, None], M[None]) + a2 * np.eye(n); L = np.linalg.cholesky(K); Z = np.linalg.solve(L, np.column_stack([A, M])); y = np.linalg.solve(L, D); pr = np.r_[np.full(k, 4.), 1 / slope**2]; H = Z.T @ Z + np.diag(pr); V = np.linalg.inv(H)
    x = V @ (Z.T @ y + pr * np.r_[np.full(k, .5), 0]); s2 = np.diag(V)[:k]; free = 1 / np.maximum(1 / s2 - 4, 1e-12); r = y - Z @ np.r_[np.full(k, .5), 0]
    like = -.5 * (np.linalg.slogdet(np.eye(n) + (Z / pr) @ Z.T)[1]) - np.log(np.diag(L)).sum() - .5 * r @ np.linalg.solve(np.eye(n) + (Z / pr) @ Z.T, r) if one else None
    return x[:k], np.sqrt(s2), np.sqrt(free), like, x[k]
def share(C, m):
    """for each piece: number of its own squares, and the share of them that have a sent square within one box"""
    w = np.where(~C.kept)[0]; own = cKDTree(C.X[C.kept]).query(C.X[w])[0] > 1.5; hit = cKDTree(m).query(C.X[w])[0] < C.box; n = np.bincount(C.piece[w][own], minlength=C.n); return n, np.bincount(C.piece[w][own & hit], minlength=C.n) / np.maximum(n, 1)
def truth(C, Z):
    near = cKDTree(Z["X"]).query(C.X[~C.kept])[1]; return np.bincount(C.piece[~C.kept], Z["sent"][near], minlength=C.n) / np.maximum(C.size, 1)
