"""F1: does the object lie in the directions of the corners / faces that Select Random kept or took?   nice PYTHON -B analysis/point-source/direct.py WORK > analysis/point-source/direct.txt"""
import sys, itertools, resource, numpy as np; resource.setrlimit(resource.RLIMIT_AS, (2_800_000_000,) * 2); from scipy.spatial import cKDTree
S = sys.argv[1]; K = np.load(S + "/masks.npz"); TU = [(np.eye(3)[list(p)] * np.array(s)[:, None]) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)]; TU.sort(key=lambda t: -np.trace(t))
def zs(W, A):
    """W: weight per turn and corner, A: selections; z of the difference of the means"""
    n = A.shape[-1]; k = A.sum(-1); w = W - W.mean(1, keepdims=True); sd = W.std(1)[:, None]; return (w @ A.reshape(-1, n).T.astype(float)) / (sd * np.sqrt(np.maximum(k.ravel() * (n - k.ravel()), 1) / (n - 1)) + 1e-12)
def weights(u, d, sg, step=2000):
    """in batches of 2,000 points, so that memory stays small"""
    W = np.zeros((48, len(u)), np.float32)
    for i in range(0, len(d), step):
        e = d[i:i + step].astype(np.float32)
        for t, T in enumerate(TU): W[t] += np.exp(((u @ T).astype(np.float32) @ e.T - 1) / np.float32(sg ** 2)).sum(1)
    return W.astype(float)
def run(nm, pts, top=4):
    d = pts / np.linalg.norm(pts, axis=1)[:, None]; rows = []
    for key in [k[:-2] for k in K.files if k.endswith("|v")]:
        for md in "vf":
            u = K[f"{key}|{md}"]; u = u / np.linalg.norm(u, axis=1)[:, None]; sg = .35 * np.median(cKDTree(u).query(u, 2)[0][:, 1]); A = K[f"{key}|sel{md}"]; W = weights(u, d, sg); W = np.sqrt(W); Z = zs(W, A)
            for t, j in zip(*np.unravel_index(np.argsort(-np.abs(Z), axis=None)[:3], Z.shape)): rows.append((abs(Z[t, j]), Z[t, j], key, md, t, (j // 101 + 1) * 10, j % 101, *[float(zs(W[t:t + 1, h::2], A.reshape(-1, A.shape[-1])[j:j + 1, h::2])[0, 0]) for h in (0, 1)]))
            j = np.argmax(np.abs(Z[0])); rows.append((abs(Z[0, j]) - 1e-9, Z[0, j], key, md, "plain", (j // 101 + 1) * 10, j % 101, 0, 0))
    rows.sort(key=lambda r: -r[0]); print(nm, "tried", sum(K[k].shape[0] * K[k].shape[1] for k in K.files if "sel" in k) * 48); [print("   z %.1f (%+.1f) %s %s turn %s share %d%% seed %d; halves %.1f %.1f" % r) for r in rows[:top]]; p = [r for r in rows if r[4] in ("plain", 0)][:3]; [print("   plain turn: z %.1f (%+.1f) %s %s %s share %d%% seed %d" % r[:7]) for r in p]; sys.stdout.flush()
if __name__ == "__main__":
    C = np.load(S + "/control.npz")
    for k, t in (("a", "cube78 x3 seed 7, one Solidify .5"), ("b", "cube78 x3 seed 3, two Solidify .7")): q = C[k].mean(1); lo, hi = C[k + "box"]; run(f"CONTROL, OURS: {t}", q - (lo + hi) / 2)
    s = np.load(S + "/state.npy"); run("POINT", np.argwhere(s) - 16.); Z = np.load(S + "/par5.npz"); Q = np.load(S + "/Q.npy"); M = np.nanmean(Q, 1); M = M[np.isfinite(M[:, 0])]; run("POINT, faces", (M - Z["c"]) @ Z["R"])
