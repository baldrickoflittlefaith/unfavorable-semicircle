"""Question 1, addition: exact copies outside the ##. groups, and the records at the end.   PY -B outside.py WORK > outside.txt"""
from common import *
from stats import rows3
def longest(b):
    c = np.r_[0, np.cumsum(rows3(b))]; r = [q for q in returns(b, 8) if (c[q[2] + q[1]] - c[q[2]]) / q[1] < .2]; return (r[0][0] if r else 0), len(r), r[:5]
b = diagonal(); t, k, r = longest(b); print("DIAGONAL, outside the groups: %d returns, longest %s" % (k, r)); n = len(b); B = b.astype(int); g = np.random.default_rng(4); code = np.zeros(n - 12, int)
for q in range(12): code = code * 2 + B[q:n - 12 + q]
hi = np.bincount(code, weights=B[12:], minlength=4096); al = np.bincount(code, minlength=4096); p = np.where(al > 0, hi / np.maximum(al, 1), .135).tolist(); T = []; K = []
for _ in range(40):
    s = int(code[g.integers(0, len(code))]); u = g.random(n).tolist(); o = bytearray(n)
    for i in range(n): v = u[i] < p[s]; o[i] = v; s = (s * 2 + v) & 4095
    x, y, _r = longest(np.frombuffer(o, "u1").astype(bool)); T.append(x); K.append(y)
print("40 lists of the same short habits: changes in the longest: middle %d, highest %d; at or above DIAGONAL in %d; number: middle %d, highest %d, at or above in %d" % (np.median(T), max(T), sum(x >= t for x in T), np.median(K), max(K), sum(x >= k for x in K)), flush=True)
x = dec(next((P / "one-offs/second-channel").glob("*DIAGONAL*")), 44100, 1, "-t", "212")[0][441:int(210.02 * 44100)].astype("f8"); q = x > 0; c = np.flatnonzero(q[1:] != q[:-1]); a = (c + x[c] / (x[c] - x[c + 1])) * R / 44100
for lo, hi_ in ((155000, 155300), (159400, 159600), (163780, 163960)): print("crossings, in values:", [round(float(v), 2) for v in a[(a > lo) & (a < hi_)]])
a = a[a < 168447]; d = np.diff(a); m = 7; W7 = np.lib.stride_tricks.sliding_window_view(d, m); use = np.flatnonzero((W7.max(1) > 5) & (W7.sum(1) > 20)); from scipy.spatial import cKDTree
pr = cKDTree(W7[use]).query_pairs(.05, p=np.inf, output_type="ndarray"); z = [(round(float(a[use[j]] - a[use[i]]), 2), round(float(a[use[i]])), round(float(a[use[j]]))) for i, j in pr if use[j] - use[i] >= m]; print("rows of 8 crossings that are not of the ##. kind: %d; pairs with all 7 spacings equal within 0.05: %d" % (len(use), len(z)))
for v in sorted(z, key=lambda v: v[1])[:60]: print("   distance %.2f values, places %d and %d" % v)
