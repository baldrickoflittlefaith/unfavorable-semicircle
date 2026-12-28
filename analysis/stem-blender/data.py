"""STEM's groups: middles and corners of every round, turned back onto the first. import only."""
import numpy as np
R = 49032; V = "viewer/composites/"
def raw(n): return np.fromfile(V + n + ".rgb", np.uint8).reshape(-1, 3).astype(float)
def turn(A, B, w=None):
    """turn (or mirrored turn), shift, one scale taking B onto A, least squares -> function, dict"""
    ca, cb = A.mean(0), B.mean(0); a, b = A - ca, B - cb; u, s, vt = np.linalg.svd(b.T @ a); r = u @ vt; k = s.sum() / (b ** 2).sum()
    return (lambda x: (x - cb) @ r * k + ca), dict(r=r, k=k, mirror=np.linalg.det(r) < 0)
def groups(name="one-offs/stem"):
    P = raw(name); n = len(P) // 6; g = P[:n * 6].reshape(n, 6, 3); return g
def corners(g): return np.stack([(g[:, 0] + g[:, 5]) / 2, g[:, 1], (g[:, 2] + g[:, 3]) / 2, g[:, 4]], 1)
def rounds():
    """-> corners (round, group, corner, 3); groups of a round start at 0; round 4 is cut short (nan)"""
    c = corners(groups()); out = [c[:R]]; m0 = c[7:R].mean(1)
    for k in (1, 2, 3):
        b = c[k * R:(k + 1) * R]; j = len(b); f, _ = turn(m0[:j - 7], b[7:].mean(1)); q = np.full((R, 4, 3), np.nan); q[:j] = f(b.reshape(-1, 3)).reshape(-1, 4, 3); out.append(q)
    return np.array(out)
def local(A, a, n=1024):
    """rounds of one stretch turned again on each other (the turn of the whole round is not exact enough for a part): average and noise of the average (three directions together)"""
    X = [x[a:a + n] for x in A if np.isfinite(x[a:a + n]).all()]; m = np.mean(X, 0)
    for _ in range(4): X = [turn(m, x)[0](x) for x in X]; m = np.mean(X, 0)
    k = len(X); s = np.sqrt(sum(((x - m) ** 2).sum(1).mean() for x in X) / (k - 1)); return m, s / np.sqrt(k), X
