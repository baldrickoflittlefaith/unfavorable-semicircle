"""H2 / C1: POINT's full / empty states against made objects.   nice PYTHON -B analysis/point-source/compare.py WORK made.npz > ..."""
import sys, itertools, resource, numpy as np; resource.setrlimit(resource.RLIMIT_AS, (2_800_000_000,) * 2); from scipy.ndimage import gaussian_filter as gf
S = sys.argv[1]; Z = np.load(S + "/" + sys.argv[2]); row, B = Z["row"], Z["bits"]; s = np.load(S + "/state.npy").astype(np.float32); ix = np.indices((33,) * 3) // 8; ev = (ix.sum(0) % 2 == 0)[1:32, 1:32, 1:32]; box = np.linalg.norm(np.indices((33,) * 3) - 16., axis=0)[1:32, 1:32, 1:32] < 17
TU = sorted([(p, f) for p in itertools.permutations(range(3)) for f in itertools.product((1, -1), repeat=3)], key=lambda t: -sum((t[0][i] == i) * t[1][i] for i in range(3)))
def turn(g, t): return g.transpose(t[0])[::t[1][0], ::t[1][1], ::t[1][2]]
def nrm(a): a = a - a.mean(1, keepdims=True); return a / (np.linalg.norm(a, axis=1, keepdims=True) + 1e-9)
def vec(g, w): return g[1:32, 1:32, 1:32][w]
out = {}
for nm, f in (("exact", lambda g: g), ("blurred 1.5", lambda g: gf(g, 1.5))):
    for h, w in (("even", ev & box), ("odd", ~ev & box)):
        P = nrm(np.array([vec(f(turn(s, t)), w) for t in TU])); o = []
        for i in range(0, len(B), 250): G = np.unpackbits(B[i:i + 250], axis=1)[:, :33 ** 3].reshape(-1, 33, 33, 33).astype(np.float32); o.append(nrm(np.array([vec(f(g), w) for g in G])) @ P.T)
        out[nm, h] = np.concatenate(o)
    e, o = out[nm, "even"], out[nm, "odd"]; print(f"{nm}: {len(B)} objects x 48 turns; spread of the scores, odd half {o.std():.3f}")
    for lab, k in (("any turn", e), ("plain turn", e[:, :1])):
        for j in np.argsort(-k, axis=None)[:8]: a, t = np.unravel_index(j, k.shape); print(f"   {lab}: even {e[a, t]:.3f} odd {o[a, t]:.3f} turn {t} settings {row[a].round(3).tolist()} (last: faces)")
n = row[:, -1]; k = np.abs(n - 2672) <= 5; print("objects with 2,672 faces plus or minus 5:", k.sum(), row[k].tolist()[:12]); np.savez(S + "/score-" + sys.argv[2], e=out["exact", "even"], o=out["exact", "odd"], be=out["blurred 1.5", "even"], bo=out["blurred 1.5", "odd"])
