"""S10 and S11.   nice PYTHON -B analysis/blender-steps/control2.py WORK > analysis/blender-steps/control2.txt"""
import sys; sys.path[:0] = ["analysis/blender-steps", "analysis/stem-blender", "analysis/remesh-order"]; from level2 import *; import rule, itertools, numba as nb; from data import groups
W = sys.argv[1]; r = np.random.default_rng(1); Y = np.array([[.257, .504, .098], [-.148, -.291, .439], [.439, -.368, -.071]]); I = np.linalg.inv(Y); g = groups(); raw = np.concatenate([g[29215 + k * 49032:49032 + k * 49032] for k in range(3)]).reshape(3, -1, 6, 3)
def stats(P, t): f = P.reshape(3, -1, 3); print(f"{t}: frames equal to the one before {np.mean([(np.diff(x, axis=0) == 0).all(1).mean() for x in f]):.3f}, colours in a round {[len(np.unique(x, axis=0)) for x in f]}", end="; ")
@nb.njit
def hold(y, h):
    o = np.empty_like(y); c = y[0].copy()
    for i in range(len(y)):
        for k in range(3):
            if abs(y[i, k] - c[k]) > h[k]: c[k] = np.round(y[i, k])
            o[i, k] = c[k]
    return o
def rig(a, b): ca, cb = a.mean(0), b.mean(0); u, s, v = np.linalg.svd((b - cb).T @ (a - ca)); R = u @ v; return (b - cb) @ R + ca
def back(P):
    X = [p.mean(1) for p in P]; m = X[0]
    for _ in range(5): X = [rig(m, x) for x in X]; m = np.mean(X, 0)
    return m, np.sqrt(np.var(X, 0, ddof=1).mean() / 3)
stats(raw, "STEM's ball"); m, s = back(raw); print("noise of the average", s.round(3), "spread", m.std(0).round(2), flush=True)
def lst(sign, D=5):
    n = 2 ** D; R0 = rule.remesh(D); P = []; K = []
    for d in range(3): A = [slice(0, n)] * 3; B = list(A); B[d] = slice(1, n + 1); w = np.argwhere((sign[tuple(A)] != sign[tuple(B)]) & (R0[d] >= 0)); e = np.eye(3); u, v = e[(d + 1) % 3], e[(d + 2) % 3]; P.append(np.stack([w + .5 * e[d] + a * u + b * v for a, b in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))], 1) - n / 2); K.append(R0[d][tuple(w.T)])
    return np.concatenate(P)[np.argsort(np.concatenate(K))]
G = np.stack(np.meshgrid(*[np.arange(33)] * 3, indexing="ij"), -1) - 16.; rad = np.linalg.norm(G, axis=-1); L = lst((rad < 14.4) & (r.random(rad.shape) < .5)); size = np.sqrt((m.var(0).mean() - s ** 2) / L.mean(1).var(0).mean()); T = Ro.random(3, random_state=4).as_matrix()
for h in (.5, .8, 1.1, 1.4, 1.7, 2.0):
    out = []
    for k in range(3): f = (L * size)[:, [0, 1, 2, 2, 3, 0]].reshape(-1, 3) @ T[k] + raw[k].mean((0, 1)); y = hold(f @ Y.T, np.array([h, h, h])); out.append(np.round(y @ I.T).reshape(-1, 6, 3))
    out = np.array(out); stats(out, f"CONTROL, OURS, held to {h}"); m, s = back(out); print("noise", s.round(3), end="; "); v, e, R, c, _ = fit(m, 6000); print(f"first cut {v:.2f} {e.tolist()}, second", second(m, R, c, e), flush=True)
