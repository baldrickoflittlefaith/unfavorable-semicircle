"""SLIM: does the list go in threes, and what is the difference between SLIM 0 and SLIM 3? Rules S1 to S4 and 3A of CHECKS.txt.   nice PYTHON -B analysis/slim-order/threes.py > analysis/slim-order/threes.txt"""
import numpy as np; from scipy.spatial import cKDTree; from periods import raw, slim, white
np.set_printoptions(precision=3, suppress=True, linewidth=200); L = lambda x: np.linalg.norm(x, axis=-1); YES = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 2)]; NO = [(0, 2), (1, 2), (2, 0), (2, 1)]
def nxt(P, s, k=1, par=None):
    T = P[s:s + (len(P) - s) // 3 * 3].reshape(-1, 3, 3); a, b = T[:-k], T[k:]; a, b = (a, b) if par is None else (a[par::2], b[par::2]); return np.array([[(L(b[:, j] - a[:, i]) <= 2).mean() for j in range(3)] for i in range(3)])
V = [raw(f"series/slim-{v}") for v in range(4)]
print("S1. share of threes with corner a (row) equal, within 2 levels, to corner b (column) of the next three")
for v in (1, 2, 0, 3):
    for s in range(3): m = nxt(V[v], s); lo, hi = min(m[p] for p in YES), max(m[p] for p in NO); print(f"  SLIM {v}, threes from frame {s}: {m.round(4).tolist()} | smallest of the five {lo:.4f}, largest of the four {hi:.4f}: {'passes' if lo >= 2 * hi else 'fails'}")
    print("    triangle pairs (3 = next 1, 1 = next 3), even and odd threes:", [(round(m[2, 0], 4), round(m[0, 2], 4)) for m in (nxt(V[v], 0, 1, 0), nxt(V[v], 0, 1, 1))], "| any corner shared with the three 1, 2 ... 8 later:", [round(float(np.mean((L(V[v][3 * k:21600].reshape(-1, 3, 1, 3) - V[v][:21600 - 3 * k].reshape(-1, 3, 3)[:, None]) <= 2).any((1, 2)))), 4) for k in range(1, 9)])
    p = V[v][:21600].reshape(-1, 3, 3); w = np.stack([L(p[:, i] - p[:, j]) for i, j in ((0, 1), (1, 2), (0, 2))], 1); q = np.concatenate([V[v][1:21601]]).reshape(-1, 3, 3); print("    middle distance inside a three, 1-2, 2-3, 1-3:", np.median(w, 0).round(1), "| random pair", np.median(L(V[v] - np.random.default_rng(0).permutation(V[v]))).round(1))
a, b = slim(); n = len(a); rng = np.random.default_rng(0)
print("S2. pairs 1 to 30 frames apart, equal in one video; share equal in the other at the same frames")
for nm, x, y in (("equal in SLIM 0, looked up in SLIM 3", a, b), ("equal in SLIM 3, looked up in SLIM 0", b, a)):
    hit = tot = base = nb = 0; dist = []
    for k in range(1, 31): e = L(x[k:] - x[:-k]) <= 2; d = L(y[k:] - y[:-k]); hit += (d[e] <= 2).sum(); tot += e.sum(); base += (d <= 2).sum(); nb += len(d); dist.append(d[e])
    r = L(y - rng.permutation(y)); dist = np.concatenate(dist); print(f"  {nm}: {tot} pairs, {hit/tot:.3f} equal; all pairs so near in the list {base/nb:.4f}, random pairs {(r <= 2).mean():.4f} | their distance in the other video, 10th 25th 50th 75th 90th in 100: {np.percentile(dist, [10, 25, 50, 75, 90]).round(1)}")
print("S3. pairs over 100 frames apart, by distance in SLIM 0: distance in SLIM 3 (10th, 25th, 50th, 75th, 90th in 100), number")
t = cKDTree(a); p = t.query_pairs(12, output_type="ndarray"); p = p[np.abs(p[:, 0] - p[:, 1]) > 100]; da, db = L(a[p[:, 0]] - a[p[:, 1]]), L(b[p[:, 0]] - b[p[:, 1]])
for lo, hi in ((-1, 1), (1, 2), (2, 3), (3, 5), (5, 8), (10, 12)): u = (da > lo) & (da <= hi); print(f"  {max(lo,0)} to {hi} levels:", np.percentile(db[u], [10, 25, 50, 75, 90]).round(1), int(u.sum()), "| equal in SLIM 3: %.3f" % (db[u] <= 2).mean())
print("  random pairs:", np.percentile(L(b - rng.permutation(b)), [10, 25, 50, 75, 90]).round(1)); print("  difference SLIM 0 - SLIM 3 turned back, share within 1, 2, 3, 5, 10 levels:", [(round(float((L(a - b) < q).mean()), 4)) for q in (1, 2, 3, 5, 10)])
print("S4. slow wave: best period and strength (chance 6, spread 3.5)"); ps = np.arange(335, 350, .05)
for v in range(4): w = white(V[v]); t = np.arange(len(w)); E = [(np.abs(np.exp(-2j * np.pi * t / q) @ w) ** 2).sum() / len(w) * 2 for q in ps]; print(f"  SLIM {v}: {ps[int(np.argmax(E))]:.2f} frames, {max(E):.0f}")
t = np.arange(n); u = [np.exp(-2j * np.pi * t / 342.5) @ x * 2 / n for x in (a, b)]; print("  wave in the shared stretch, levels in the three colours: SLIM 0", np.abs(u[0]), "SLIM 3 turned back", np.abs(u[1]), "| agreement (1 = same size and phase order) %.3f" % (abs(np.vdot(*u)) / np.linalg.norm(u[0]) / np.linalg.norm(u[1])), "phase apart %.0f degrees" % np.degrees(np.angle(np.vdot(*u))))
print("3A. each point of SLIM 0 averaged with the points k before and after; root mean square miss against SLIM 3 (best single shrink allowed for all)")
def miss(k):
    c = a.copy(); m = np.ones(n)
    if k: c[k:] += a[:-k]; m[k:] += 1; c[:-k] += a[k:]; m[:-k] += 1
    c /= m[:, None]; s = (c * b).sum() / (c * c).sum(); return float(np.sqrt(((b - s * c) ** 2).sum(1).mean()))
print("  not averaged %.2f | k = 3 %.2f, 6 %.2f, 343 %.2f, 685 %.2f | 20 wrong k's: lowest %.2f, highest %.2f" % (miss(0), miss(3), miss(6), miss(343), miss(685), *(f([miss(int(k)) for k in np.random.default_rng(3).integers(700, 7000, 20)]) for f in (min, max))))
