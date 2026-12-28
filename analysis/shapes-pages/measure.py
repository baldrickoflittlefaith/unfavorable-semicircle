"""The 3D shapes measured in one way, from the saved frame colours in viewer/composites/. One number a frame, no fitting except where said.
nice python3 -B analysis/shapes-pages/measure.py > analysis/shapes-pages/measure.txt      (from the project folder)
SIZE: the box that holds the middle 98% of the points, each colour apart (1st to 99th in 100), near-black frames (all three under 25) left out.
STEP: middle distance from one entry of the list to the next, and between two entries picked at random. A small share means that neighbours in the list are neighbours in space.
PLACE: of the largest 1% of steps from frame to frame, the share at the commonest place in a cycle of m frames (even share = 1/m). A cycle counts as held when this is near 1."""
import numpy as np
V = "viewer/composites/"; rd = lambda p: np.fromfile(V + p + ".rgb", np.uint8).reshape(-1, 3).astype(np.float32); g = np.random.default_rng(0)
N = lambda a: np.sqrt((a ** 2).sum(-1))
def report(name, P, L=None):
    """P: every frame. L: the list, one row an entry, if entries are not frames"""
    lit = P.max(1) >= 25; Q = P[lit]; lo, hi = np.percentile(Q, [1, 99], axis=0); u = len(np.unique(Q.astype(int) @ [65536, 256, 1]))
    L = P if L is None else L; L = L[np.nan_to_num(L).max(1) >= 25]; s = np.median(N(np.diff(L, axis=0))); i, j = g.integers(0, len(L), (2, 200000)); r = np.median(N(L[i] - L[j]))
    print(f"\n{name}: {len(P)} frames, {(~lit).sum()} near black, {u} different colours, {len(L)} entries used\n  size (middle 98%) red {hi[0]-lo[0]:.0f}, green {hi[1]-lo[1]:.0f}, blue {hi[2]-lo[2]:.0f}; middle {np.median(Q,0).round().astype(int).tolist()}; all {np.ptp(Q,0).astype(int).tolist()}\n  step {s:.1f}, random pair {r:.1f}, share {s/r:.2f}")
def cycle(name, P):
    d = N(np.diff(P[:600000], axis=0)); lit = P[:600000].max(1) >= 25; d[~(lit[1:] & lit[:-1])] = 0; w = np.flatnonzero(d > max(np.quantile(d, .99), 2)); o = []
    for m in range(2, 13): c = np.bincount(w % m, minlength=m) / len(w); o.append(f"{m}: {c.max():.2f}")
    print("  largest steps on one place in m frames |", ", ".join(o))
def held(P, m, k=0): n = (len(P) - k) // m; return np.median(P[k:k + n * m].reshape(n, m, 3), 1)

b = [rd(f"series/breadth-{i}") for i in (0, 1)]; report("BREADTH, both", np.concatenate(b)); cycle("", b[0])
c = np.median(np.concatenate(b), 0); r = N(np.concatenate(b) - c); print("  share within 30 of the middle %.3f, beyond 95 %.4f" % ((r < 30).mean(), (r > 95).mean())); h = np.histogram(r, 70, (0, 140))[0] / (np.arange(1, 71) ** 3 - np.arange(70) ** 3); print("  points per volume, by 2 levels from the middle, peaks at", [2 * i + 1 for i in range(1, 69) if h[i] > 1.3 * h[i - 1] and h[i] >= h[i + 1] or i > 1 and h[i] > h[i-1] and h[i] > h[i+1]])
same = (np.diff(b[0], axis=0) == 0).all(1); print("  frames of BREADTH 0 equal to the one before, by place in 90:", [i for i, v in enumerate(np.bincount((np.flatnonzero(same) + 1) % 90, minlength=90) / (len(b[0]) / 90)) if v > .5], "all together %.3f" % same.mean())

s = rd("one-offs/stem"); k = 0; q = s[:len(s) // 6 * 6].reshape(-1, 6, 3); report("STEM", s, q.mean(1)); cycle("", s)
for a, e, t in ((0, 7, "first seven groups"), (7, len(q), "the rest")): m = N(q[a:e, [0, 1, 2, 3, 4, 0]] - q[a:e, [1, 2, 3, 4, 5, 5]]).mean(0); print("  ", t, "mean distance between places 1-2 2-3 3-4 4-5 5-6 1-6:", m.round(2).tolist())
report("STEM, first round without the first seven squares", s[42:49032 * 6], q[7:49032].mean(1))

for i in (0, 1): L = rd(f"series/locus-{i}"); report(f"LOCUS {i}", L, held(L, 6, 1)); cycle("", L)
L = np.concatenate([rd(f"series/locus-{i}") for i in range(16)]); report("LOCUS, all", L[::3]); del L

sl = [rd(f"series/slim-{i}") for i in range(4)]
for i, x in enumerate(sl): report(f"SLIM {i}", x)
A, B = sl[0], sl[3][5850:]; A = A[:len(B)]; a, e = A - A.mean(0), B - B.mean(0); u, w, vt = np.linalg.svd(e.T @ a); R = u @ np.diag([1, 1, np.linalg.det(u @ vt)]) @ vt; back = e @ R
print("  SLIM 3 turned back on SLIM 0: %d frames, turn %.1f degrees, correlation %.3f; spread of half the difference, by direction %s" % (len(A), np.degrees(np.arccos((np.trace(R) - 1) / 2)), np.corrcoef(back.ravel(), a.ravel())[0, 1], np.sqrt(np.linalg.eigvalsh(np.cov(((a - back) / 2).T))).round(1).tolist())); report("SLIM 0 and 3 averaged", (a + back) / 2 + 128)

cu = rd("one-offs/cullet"); q = cu[:len(cu) // 6 * 6].reshape(-1, 6, 3); report("CULLET", cu, q[:, [0, 1, 2, 4]].mean(1)); cycle("", cu); m = N(q[:, [0, 1, 2, 3, 4, 0]] - q[:, [1, 2, 3, 4, 5, 5]]).mean(0); print("   mean distance between places 1-2 2-3 3-4 4-5 5-6 1-6:", m.round(2).tolist())

d = np.concatenate([rd(f"series/dual-{i}") for i in range(10)]); q = d[:len(d) // 2 * 2].reshape(-1, 2, 3); report("DUAL", d, q[:, 0]); cycle("", d); print("   distance inside a pair: middle %.2f, mean %.2f; to the next pair, middle %.2f" % (np.median(N(q[:, 0] - q[:, 1])), N(q[:, 0] - q[:, 1]).mean(), np.median(N(q[1:, 0] - q[:-1, 1]))))
ro, l12 = rd("one-offs/root"), rd("series/locus-12"); report("ROOT", ro, held(ro, 6, 1)); cycle("", ro); kb = [set(np.flatnonzero(x.max(1) <= 8).tolist()) for x in (ro, l12)]; print("   black frames (all three 8 or under): ROOT %d, LOCUS 12 %d, shared %d" % (len(kb[0]), len(kb[1]), len(kb[0] & kb[1])))
ok = (ro.max(1) > 40) & (l12.max(1) > 40); X = np.c_[l12, np.ones(len(l12))]; w = np.flatnonzero(ok); M = np.linalg.lstsq(X[w[::2]], ro[w[::2]], rcond=None)[0]; t = w[1::2]; res = ro[t] - X[t] @ M; print("   ROOT = LOCUS 12 x matrix + shift, fitted on every second frame, scored on the others: explained by colour", (1 - res.var(0) / ro[t].var(0)).round(3).tolist(), "typical miss %.2f" % np.median(N(res)), "\n   red, green, blue of ROOT from (red, green, blue, shift):", M.T.round(2).tolist())
mo = rd("series/moth-0"); report("MOTH 0", mo, mo[::18]); cycle("", mo); x = mo[mo.max(1) > 25]; x = x - x.mean(0); print("   spread in three directions", np.sqrt(np.linalg.eigvalsh(np.cov(x.T))).round(2).tolist())
G = rd("one-offs/golden"); G = G[:769 * 769].reshape(769, 769, 3)
for n, y0, y1, x0, x1 in (("top left", 0, 384, 0, 384), ("top right", 0, 384, 384, 769), ("bottom left", 384, 673, 0, 384), ("bottom right", 384, 673, 384, 769)): report("GOLDEN, " + n, G[y0:y1, x0:x1].reshape(-1, 3))
