"""C5: the clean edges of part 1 on one rising path through Blender's list.   nice PYTHON -B analysis/breadth-steps/path.py BP BS > analysis/breadth-steps/path.txt   (BP: work folder of breadth-model, BS: folder with list-279.npz). Leaves BS/path.npy: edge, slot (-1 none), miss"""
import numpy as np, sys; BP, BS = sys.argv[1:3]; sys.argv = ["", BP]; sys.path.insert(0, "analysis/breadth-model"); from cube import load, rot, T
F, r = load(); a = np.load(BS + "/list-279.npz"); v0 = a["v0"] / np.linalg.norm(a["v0"], axis=1)[:, None]; e0 = a["e0"]; NV, NE = len(v0), len(e0); CUT = 1.8; SIG = .45; rng = np.random.default_rng(0)
A, B, C, D = 18464, 98816, NE * 15, 16 * NV * 15; SEC = [(0, 4236, "Y"), (4236, 4532, "own0"), (4532, 10614, "Z"), (10614, 15565, "own")]
inner = ((r > 7) & (r < 30)).all(1); U = F / np.linalg.norm(F, axis=-1, keepdims=True)
def places(first=2, v=v0): return np.einsum("jab,kbc,nc->jkna", np.array([rot(1, j * T) for j in range(16)]), np.array([rot(first, k * T) for k in range(16)]), v)     # step Y, step of the first turn, corner
def slots(e):
    """for each section: slot number, corner a (j, k, c), corner b"""
    out = {}; q = np.arange
    j, k, c = [x.ravel() for x in np.meshgrid(q(16), q(16), q(NV), indexing="ij")]; out["Y"] = (A + j * 6176 + k * NV + c, (j, k, c), ((j + 1) % 16, k, c))
    n, j = [x.ravel() for x in np.meshgrid(q(NE), q(1, 16), indexing="ij")]; out["own0"] = (A + B + n * 15 + j - 1, (j, 0 * j, e[n, 0]), (j, 0 * j, e[n, 1]))
    k, c, j = [x.ravel() for x in np.meshgrid(q(16), q(NV), q(1, 16), indexing="ij")]; out["Z"] = (A + B + C + (k * NV + c) * 15 + j - 1, (j, k, c), (j, (k + 1) % 16, c))
    n, k, j = [x.ravel() for x in np.meshgrid(q(NE), q(1, 16), q(1, 16), indexing="ij")]; out["own"] = (A + B + C + D + (n * 15 + k - 1) * 15 + j - 1, (j, k, e[n, 0]), (j, k, e[n, 1]))
    return out
def cands(Q, S, which):
    I, Sl, M = [], [], []
    for lo, hi, nm in SEC:
        s, a_, b_ = S[nm]; X, Y = Q[a_], Q[b_]
        for i in which[(which >= lo) & (which < hi)]:
            ra, rb = r[i]; f = lambda P, R: ra * ra * (2 - 2 * P @ U[i, 0]) + rb * rb * (2 - 2 * R @ U[i, 1]); m = np.minimum(f(X, Y), f(Y, X)); w = np.flatnonzero(m < CUT ** 2); I.append(np.full(len(w), i)); Sl.append(s[w]); M.append(m[w])
    return np.concatenate(I), np.concatenate(Sl), np.concatenate(M)
def path(I, Sl, M, N=394240):
    """heaviest strictly rising path, a Fenwick tree of best sums"""
    W = 8 - M / (2 * SIG ** 2); best = np.zeros(N + 2); arg = np.full(N + 2, -1); prev = np.full(len(I), -1); tot = np.zeros(len(I)); st = np.flatnonzero(np.r_[True, np.diff(I) > 0]); en = np.r_[st[1:], len(I)]
    for s, e in zip(st, en):
        for q in range(s, e):
            x = Sl[q]; b, g = 0., -1
            while x > 0:
                if best[x] > b: b, g = best[x], arg[x]
                x -= x & -x
            tot[q], prev[q] = b + W[q], g
        for q in range(s, e):
            x = Sl[q] + 1
            while x <= N + 1:
                if tot[q] > best[x]: best[x], arg[x] = tot[q], q
                x += x & -x
    q = int(np.argmax(tot)); P = []
    while q >= 0: P.append(q); q = prev[q]
    return np.array(P[::-1])
if __name__ == "__main__":
    W = np.flatnonzero(inner); print("clean edges of part 1:", len(W), flush=True)
    def run(nm, Q, e, sub):
        c = cands(Q, slots(e), sub); p = path(*c); print(f"{nm:58s} candidates an edge {len(c[0]) / len(sub):5.1f}; edges on the path {len(p)} of {len(sub)} = {len(p) / len(sub):.3f}; middle miss {np.sqrt(np.median(c[2][p])):.2f}; by section", [round(((c[0][p] >= lo) & (c[0][p] < hi)).sum() / max(1, ((sub >= lo) & (sub < hi)).sum()), 3) for lo, hi, _ in SEC], flush=True); return c, p
    c, p = run("cube x 3, turns Z, Y", places(), e0, W); out = np.full((len(F), 2), -1.); out[c[0][p], 0] = c[1][p]; out[c[0][p], 1] = np.sqrt(c[2][p]); np.save(BS + "/path.npy", out)
    H = W[::3]; run("the same, every third edge", places(), e0, H); run("turns X, Y, no quarter turn", places(0), e0, H); run("turns X, Y, quarter turn (as in cube.py)", places(0, v0 @ rot(1, 4 * T).T), e0, H); run("turns Z, Y, list of BREADTH read backwards" , places(v=v0[::-1]), NV - 1 - e0[::-1], H)
    for t in range(3): q = rng.permutation(NV); inv = np.argsort(q); run(f"turns Z, Y, corner and edge lists shuffled ({t + 1})", places(v=v0[q]), inv[e0][rng.permutation(NE)], H)
