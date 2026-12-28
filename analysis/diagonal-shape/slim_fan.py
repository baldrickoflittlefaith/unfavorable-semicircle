"""Check 6: SLIM's threes from frame 2."""
import sys, numpy as np; from common import *; from corners import turned
sys.path.insert(0, "analysis/slim-order"); from periods import raw, slim
rng = np.random.default_rng(5); np.set_printoptions(precision=4, suppress=True, linewidth=200)
def threes(x, s=2): return x[s:s + (len(x) - s) // 3 * 3].reshape(-1, 3, 3)
def pairs(P, k, t, least):
    a, b = P, P[:, [1, 2, 0]]; u = L(a - b) >= least; w = u[k:, :, None] & u[:-k, None]; e = lambda x, y: L(x[k:, :, None] - y[:-k, None]) <= t; return e(a, b) & e(b, a) & w, e(a, a) & e(b, b) & w
def count(P, t, least=8., K=16): r = [[int(m.sum()) for m in pairs(P, k, t, least)] for k in range(1, K + 1)]; return np.array(r)
def swap(P, near=15.):
    from scipy.spatial import cKDTree; h = cKDTree(P[:, 0]).query_ball_point(P[:, 0], near); o = P.copy()
    for i, x in enumerate(h): o[i, 1] = P[rng.choice(x), 1]; o[i, 2] = P[rng.choice(x), 2]
    return o
V = [raw(f"series/slim-{v}") for v in range(4)]
print("6a. share of threes from frame 2 with corner A B C (row) equal within 2 levels to corner A B C (column) of the three k later")
for v in range(4): T = threes(V[v]); print(f"  SLIM {v}:", " | ".join(f"k={k} " + str((L(T[k:, None] - T[:-k, :, None]) <= 2).mean(0).round(3).tolist()) for k in (1, 2, 3)))
print("6b. within 2 levels, opposite : same-way")
for v in range(4): T = threes(V[v]); print(f"  SLIM {v}: {count(T, 2).sum(0)} | swapped {count(swap(T), 2).sum(0)} | half turned {count(turned(T, rng), 2).sum(0)} | from frame 0 {count(threes(V[v], 0), 2).sum(0)}")
a, b = slim()
for s in range(3):
    A, B = threes(a, s), threes(b, s)
    for nm, X, Y in (("SLIM 0 then 3", A, B), ("SLIM 3 then 0", B, A)):
        hit = tot = rh = rt = 0; both = 0
        for k in range(1, 17):
            o = pairs(X, k, 2, 8)[0]; i, p, q = np.nonzero(o); f = lambda i: np.maximum(L(Y[i + k, p] - Y[i, (q + 1) % 3]), L(Y[i + k, (p + 1) % 3] - Y[i, q])); d = f(i); hit += (d <= 8).sum(); both += (d <= 2).sum(); tot += len(i)
            for _ in range(20): r = rng.integers(0, len(Y) - k, len(i)); rh += (f(r) <= 8).sum(); rt += len(i)
        print(f"  shared stretch, its threes from frame {s}, {nm}: {tot} opposite pairs; in the other copy equal within 8: {hit / max(tot, 1):.3f}, within 2: {both / max(tot, 1):.3f}; at random {rh / max(rt, 1):.3f}")
print("6c. edges of 24 levels and more; opposite less same-way within 16, by tolerance")
for v in range(4): T = threes(V[v]); n = (L(T - T[:, [1, 2, 0]]) >= 24).sum(); r = [(t, *count(T, t, 24).sum(0).tolist()) for t in (1, 2, 3, 4, 6, 8, 12)]; print(f"  SLIM {v}: {n} edges;", " ".join(f"{t}: {o}-{s}={o - s} ({200 * (o - s) / n:.1f}%)" for t, o, s in r))
print("6d. by k, 2 levels, the four videos together")
R = sum(count(threes(x), 2, 8, 200) for x in V); z = (R[:, 0] - R[:, 1]) / np.sqrt(np.maximum(R.sum(1), 1)); print("  first ten:", R[:10].tolist(), "| over 16:", R[16:].sum(0).tolist(), "| stand out:", [i + 1 for i in range(200) if z[i] >= 5 and R[i].sum() >= 10])
