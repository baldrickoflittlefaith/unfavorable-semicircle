"""TEST D, second step. PY pictures_second.py > pictures_second.txt: pictures that met the first mark, against a fair null. The undone text order keeps many neighbouring blocks together; here the same runs of blocks are put in random order, for every block length and counting, and the best of the whole search is taken, 1,000 times."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pictures import *
g = np.random.default_rng(5); Z = np.load(P + "analysis/shared-sources/set.npz")
def fair(p, W, reps):
    base = rough(p, W); S = []
    for B in blocks(len(p), W):
        n = -(-len(p) // B)
        for first in (0, 1):
            o = textorder(n, first)
            if (o == np.arange(n)).all(): continue
            at = np.empty(n, int); at[o] = np.arange(n); runs = np.split(at, np.flatnonzero(np.diff(at) != 1) + 1); S.append((B, n, runs))
    def value(B, n, at): o = np.empty(n, int); o[at] = np.arange(n); return rough(p[frames(len(p), B, o)], W) / base
    real = min((value(B, n, np.concatenate(r)), B, n) for B, n, r in S)
    null = [min(value(B, n, np.concatenate([r[i] for i in g.permutation(len(r))])) for B, n, r in S) for _ in range(reps)]
    return real, np.array(null)
for k in sys.argv[1:]:
    a = Z[k].astype(np.int16); r, q = fair(a.reshape(-1, 3), a.shape[1], 1000); print(f"{k}\tbest {r[0]:.4f} at {r[1]} frames, {r[2]} blocks\trandom order of the same runs, best of the same search: middle {np.median(q):.4f}, lowest {q.min():.4f}\tp {(1 + (q <= r[0]).sum()) / 1001:.3f}", flush=True)
