"""python stack.py : checks 4e and 4f. H in the first 45 blocks of 1,000 frames of JALVINSACH."""
import sys, numpy as np; sys.path.insert(0, "analysis/harvest-marks")
from common import *
c = np.fromfile("viewer/composites/one-offs/jalvinsach.rgb", np.uint8).reshape(-1, 3).astype(int); x = (c.mean(1) > 12).astype(int); R = 40; r = np.random.default_rng(11)
def place(h, b, a=0, z=700):
    """best place in block b, -40 to 40, from marks a to z: (units, place, lit on white, lit)"""
    p = h[a:z].mean(); o = []
    for d in range(-R, R + 1):
        w = x[b * 1000 + d + a:b * 1000 + d + z]; k = w.sum(); q = (w & (h[a:z] > 0)).sum(); o.append(((q - k * p) / np.sqrt(max(k, 1) * p * (1 - p)), d, int(q), int(k)))
    return min(o)
blocks = range(1, 249); P = {b: place(H, b) for b in blocks}
S = np.array([[place(h, b)[0] for b in range(1, 61)] for h in [shufB(H, r) for _ in range(200)]]); lim = np.quantile(S, .001)
print("one block, best of 81 places: 200 shuffles B in 60 blocks: middle %.1f, one in 1,000 under %.1f, extreme %.1f" % (np.median(S), lim, S.min())); g = [b for b in blocks if P[b][0] < lim]; print("blocks of H beyond the 1-in-1,000 line:", len(g), "of 248:", g)
for nm, h in (("backwards", H[::-1]), ("swapped", 1 - H)): print("  the same,", nm, sum(place(h, b)[0] < lim for b in blocks))
A = [(place(H, b, 0, 500)[1], place(H, b, 500, 700)[1]) for b in range(1, 46)]; print("4f (i) places from marks 1-500 and from 501-700, blocks 1 to 45: equal in", sum(a == b for a, b in A), "of 45; within the first 28:", sum(a == b for a, b in A[:28]))
print("places, blocks 1 to 45:", [P[b][1] for b in range(1, 46)]); print("(ii) lit share on white / on black marks:")
for a in range(1, 61, 5):
    w = n = k = m = 0
    for b in range(a, a + 5): y = x[b * 1000 + P[b][1]:][:700]; w += y[H > 0].sum(); n += (H > 0).sum(); k += y[H < 1].sum(); m += (H < 1).sum()
    print("   blocks %2d to %2d: %.3f / %.3f" % (a, a + 4, w / n, k / m))
T = np.sum([x[b * 1000 + P[b][1] - 100:][:1000] for b in range(1, 29)], 0); print("(iii) blocks 1 to 28 stacked, lit times per column"); h = T[100:800]; print("   white marks:", np.bincount(h[H > 0]).tolist(), "columns lit 0, 1, 2 ... times"); print("   black marks:", np.bincount(h[H < 1]).tolist()); print("   100 columns before H:", np.bincount(T[:100]).tolist()); print("   200 columns after H: ", np.bincount(T[800:]).tolist())
def lag(v): v = v - v.mean(); return round(float((v[1:] * v[:-1]).sum() / (v @ v)), 2)
print("   likeness of neighbouring columns: H %.2f, before %.2f, after %.2f" % (lag(h.astype(float)), lag(T[:100].astype(float)), lag(T[800:].astype(float)))); np.save(sys.argv[1] + "/stack.npy", T) if len(sys.argv) > 1 else None
for w in (1, 3): rr = np.convolve(h, np.ones(w), "same"); best = max(((rr <= t) == (H > 0)).mean() for t in range(0, 30)); print("   H read back from the stack alone, %d columns averaged: %.3f of 700 marks right" % (w, best))
print("frames 0 to 999: lit runs", [(int(a), int(b)) for a, b in zip(np.flatnonzero(np.diff(np.r_[0, x[:1000]]) == 1)[:5], np.flatnonzero(np.diff(np.r_[x[:1000], 0]) == -1)[:5])], "colours:", np.unique(c[:910] // 16 * 16, axis=0, return_counts=True)[1].argsort()[::-1][:3].tolist(), c[:12].tolist())
