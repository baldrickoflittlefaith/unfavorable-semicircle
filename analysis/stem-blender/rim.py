"""The 128 rim faces of STEM's discs against the rule of Blender's table of addresses.   nice PYTHON -B analysis/stem-blender/rim.py WORK > analysis/stem-blender/rim.txt"""
import sys; sys.path.insert(0, "analysis/stem-blender"); from pooled import *; from scipy.optimize import linear_sum_assignment as H
Q, K = subdivide(*PLANE, 5), subdivide(*PLANE, 5, simple=True); E = {}
for q, k in zip(Q, K):                                   # outside edges, numbered as in the 2.78 edge list: square's edges (2,0) (0,1) (1,3) (3,2), 32 each, first corner to second
    for i in range(4):
        a, b = k[i], k[(i + 1) % 4]; m = (a + b) / 2
        for s, (ax, v, t) in enumerate(((0, -1, -m[1]), (1, -1, m[0]), (0, 1, m[1]), (1, 1, -m[0]))):
            if a[ax] == v and b[ax] == v: E[s, int(round((t + 1) * 16 - .5))] = (q[i] + q[(i + 1) % 4])[:2] / 2
ed = np.array([E[s, j] for s in range(4) for j in range(32)])
def rule(step, size, s, d): i = np.arange(128); p = (s + d * step * i) % size; return np.argsort(p) if len(set(p)) == 128 else None
def seqs(step, size):                                     # all different lists of the rule: a new one only when the start passes an entry
    o = rule(step, size, 0, 1)
    if o is None: return
    for d in (1, -1):
        for k in range(128): yield d, k, np.roll(o[::d], -k)
if __name__ == "__main__":
    M = rounds().mean(2); X, w = [], []
    for k in "ABDEF":
        for r in range(3): a = S[k]; f, d = turn(np.r_[sub, sub], M[r, a:a + 2048]); X.append(f(M[r, a + 2048:a + 2176])[:, :2]); w.append(1 / d["k"] ** 2)
    X = np.average(X, 0, w); D2 = ((X[:, None] - ed[None]) ** 2).sum(2); i, j = H(D2); rms = lambda o: np.sqrt(D2[np.arange(128), o].mean()); print(f"free one-to-one fit: {rms(j):.4f} (half side = 1; an edge is {np.linalg.norm(ed[1]-ed[0]):.4f})"); print("order found:", j.tolist())
    print("Solidify modifier (0 to 127 in order), best of any start, both ways:", round(min(rms(np.roll(np.arange(128)[::d], k)) for d in (1, -1) for k in range(128)), 4))
    def best(step, size):
        r = []
        for d, k, o in seqs(step, size):
            for c in range(4):
                for z in (1, -1): r.append((rms((z * o + 32 * c - (z < 0)) % 128), d, k, c, z))
        return sorted(r)
    b = best(5, 257); print("rule 5 mod 257, best five (miss, direction, start, corner first, way round):", [(round(float(x[0]), 4),) + x[1:] for x in b[:5]])
    m, d, k, c, z = b[0]; o = [x for x in seqs(5, 257) if x[0] == d and x[1] == k][0][2]; o = (z * o + 32 * c - (z < 0)) % 128; print("order by rule:", o.tolist()); np.save(sys.argv[1] + "/rim-rule.npy", o); print("same place as the free fit:", int((o == j).sum()), "within one edge:", int((np.minimum((o - j) % 128, (j - o) % 128) <= 1).sum()))
    print("rims one disc at a time, rule's miss and free fit:"); 
    for k_ in S:
        a = S[k_]; Y = np.mean([turn(np.r_[sub, sub], M[r, a:a + 2048])[0](M[r, a + 2048:a + 2176])[:, :2] for r in range(3)], 0); D = ((Y[:, None] - ed[None]) ** 2).sum(2); i, q = H(D); v = [np.sqrt(D[np.arange(128), (z * u + 32 * c - (z < 0)) % 128].mean()) for _, _, u in seqs(5, 257)]; w_ = np.argsort(v)[:2]; print("  ", k_, round(float(np.sqrt(D[np.arange(128), o].mean())), 4), "free", round(float(np.sqrt(D[i, q].mean())), 4), "own best start", int(w_[0]) if w_[0] < 128 else f"backwards {w_[0]-128}", round(float(v[w_[0]]), 4), "next", round(float(v[w_[1]]), 4))
    # rivals: the start is fixed by the first place, both ways, the numbering as found
    T = []; oth = []
    for size in range(129, 601):
        for step in range(1, 129):
            q = rule(step, size, 0, 1)
            if q is None: continue
            for d in (1, -1):
                u = q[::d]; k = [int(np.flatnonzero(u == (o[0] + e) % 128)[0]) for e in (-1, 0, 1)]; T.append((min(rms(np.roll(u, -a)) for a in k), step, size))
    T.sort(); same = [t for t in T if t[0] < 1.5 * rms(j)]; print(f"rival rules tried {len(T)} (steps 1 to 128, sizes 129 to 600, both directions): within the mark {len(same)}: {[(round(float(a),4), b, c) for a, b, c in same[:12]]}")
