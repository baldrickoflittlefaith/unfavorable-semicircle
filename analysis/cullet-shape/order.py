"""Check 1: the order of the faces. nice python -B analysis/cullet-shape/order.py READ.txt"""
import sys; sys.path.insert(0, "analysis/cullet-shape"); from common import *
V, Q, ok = load(sys.argv[1]); n = len(V); P = Q[:, C4]; good = ok.all(1); print("faces %d, all six lines well read %d" % (n, good.sum()))
def join(i, j, a, b):
    """share of pairs of faces i, j whose corners a (of i) are corners b (of j), exactly"""
    g = good[i] & good[j]; return (P[i[g]][:, a] == P[j[g]][:, b]).all((1, 2)).mean(), g.sum()
I = np.arange(n - 64); print("corners 4,3 = corners 1,2 of the next face, by place in 16:"); print("  ", [round(float(join(I[I % 16 == k], I[I % 16 == k] + 1, [3, 2], [0, 1])[0]), 3) for k in range(16)])
for w in (1, 2, 3, 4, 5, 6, 7, 8, 16, 32): print("corners 2,3 = corners 1,4 of the face %2d later, by place in 16:" % w, [round(float(join(I[I % 16 == k], I[I % 16 == k] + w, [1, 2], [0, 3])[0]), 3) for k in range(16)])
r = np.random.default_rng(1); i, j = r.integers(0, n, (2, 400000)); print("strangers: %.5f %.5f" % (join(i, j, [3, 2], [0, 1])[0], join(i, j, [1, 2], [0, 3])[0]))
