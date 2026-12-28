"""Second check, written apart from the other scripts. Lists made by Blender 2.79b with one of the three seeds changed (lead_seeds_blender.py) are compared with the clean edges read from the videos.
Pairs: a sent and a calculated edge whose ends, taken either way round, both lie within 2 levels. Score: the longest run of pairs that rises in both lists, in % of the sent edges. Only positions and order are used.
   python lead_seeds.py EDGES-0.npy EDGES-1.npy FOLDER"""
import sys, bisect, glob, re, numpy as np
from scipy.spatial import cKDTree
F = np.concatenate([np.load(f).reshape(-1, 6) for f in sys.argv[1:3]]); F = F[np.isfinite(F).all(1)]; print(len(F), "clean edges sent")
def score(C):
    C = C.reshape(-1, 6); A = np.concatenate([C, C[:, [3, 4, 5, 0, 1, 2]]]); t = cKDTree(A); near = t.query_ball_point(F, 2.0 * 2 ** .5); tail = []; one = 0
    for i, n in enumerate(near):
        n = [j for j in n if max(np.linalg.norm(A[j, :3] - F[i, :3]), np.linalg.norm(A[j, 3:] - F[i, 3:])) < 2.0]; one += bool(n)
        for j in sorted({j % len(C) for j in n}, reverse=True):
            k = bisect.bisect_left(tail, j)
            if k == len(tail): tail.append(j)
            else: tail[k] = j
    return 100 * len(tail) / len(F), 100 * one / len(F)
res = {}
for f in glob.glob(sys.argv[3] + "/lead-*.npz"): k = tuple(map(int, re.findall(r"lead-(\d+)-(\d+)-(\d+)-(-?\d+)", f)[0])); C = np.load(f)["C"]; res[k] = score(C) + (len(C),)
C = np.load(sys.argv[3] + "/lead-1-2-4-113.npz")["C"]; print("OURS: list of seeds 1, 2, 4, shuffled: in order %.1f%%, near any %.1f%%" % score(C[np.random.default_rng(0).permutation(len(C))]))
for k in sorted(res, key=lambda k: -res[k][0]): print("seeds %d %d %d, extra corner %3d   edges %d   in order %5.1f%%   near any calculated edge %5.1f%%" % (k + (res[k][2],) + res[k][:2]))
