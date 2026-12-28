"""B0b, B1, B2: BREADTH as a list of four-cornered faces, 1 2 3 3 4 1, 102 entries in 90 frames.   nice PYTHON -B analysis/breadth-point/list.py > analysis/breadth-point/list.txt"""
import numpy as np, sys; sys.path.insert(0, "analysis/breadth-point"); from places import raw
C6 = np.array([0, 1, 2, 2, 3, 0]); REP = {3, 9, 14, 19, 30, 32, 35, 46, 51, 56, 67, 72, 83, 85, 88}
def entry(s, n): return (102 * n + s) // 90                       # entry held by frame n
def same(a, b):                                                    # does the scheme (a strip of faces) call the two entries equal? next group: 4 -> 1, 3 -> 2
    name = lambda e: ("p", e // 6 + (C6[e % 6] == 3)) if C6[e % 6] in (0, 3) else ("r", e // 6 + (C6[e % 6] == 2)); return name(a) == name(b)
def starts(want):
    r = []
    for s in range(540): q = {n for n in range(90) if same(entry(s, n), entry(s, n + 1))}; r.append((len(q ^ want), s))
    return sorted(r)
S0 = None
def quads(v, s):
    """-> groups x 4 x 3, nan where a corner was left out"""
    P = raw(v); n = np.arange(len(P)); e = entry(s, n); g, c = e // 6, C6[e % 6]; m = g.max() + 1; A = np.zeros((m, 4, 3)); k = np.zeros((m, 4)); np.add.at(A, (g, c), P); np.add.at(k, (g, c), 1); return np.where(k[..., None] > 0, A / np.maximum(k, 1)[..., None], np.nan)
L = lambda x: np.linalg.norm(x, axis=-1)
def eq(Q, n, tol=2.):
    """share of groups in which corner i (row) equals corner j of the group n later"""
    d = L(Q[:-n, :, None] - Q[n:, None]); ok = ~np.isnan(d); return np.where(ok, d <= tol, 0).sum(0) / ok.sum(0)
def edges(Q, n, tol=2., least=5.):
    """groups with all corners apart: share with an edge equal to an edge n later, and opposite : same-way"""
    a, b = Q[:-n], Q[n:]; w = lambda q: np.nanmin(np.stack([L(q[:, i] - q[:, j]) for i in range(4) for j in range(i)], 1), 1) > tol; ok = ~np.isnan(a).any((1, 2)) & ~np.isnan(b).any((1, 2)); ok[ok] = w(a[ok]) & w(b[ok]); a, b = a[ok], b[ok]
    a2, b2 = np.roll(a, -1, 1), np.roll(b, -1, 1); d = lambda x, y: L(x[:, :, None] - y[:, None]); lg = L(a - a2)[:, :, None] >= least
    o, s = np.maximum(d(a, b2), d(a2, b)), np.maximum(d(a, b), d(a2, b2)); o, s = np.where(lg, o, 99).reshape(-1, 16), np.where(lg, s, 99).reshape(-1, 16); om, sm = o.min(1), s.min(1); O, S = (om <= tol) & (sm >= 2 * om), (sm <= tol) & (om >= 2 * sm)
    c = np.zeros((4, 4), int); i = o.argmin(1)[O]; np.add.at(c, (i // 4, i % 4), 1); return len(a), ((om <= tol) | (sm <= tol)).mean(), int(O.sum()), int(S.sum()), c
if __name__ == "__main__":
    r = starts(REP); print("B0b. starts by number of wrong repeats:", r[:6], "| exact:", sum(x[0] == 0 for x in r), "of 540"); s = r[0][1]
    rng = np.random.default_rng(0); T = [{n for n in range(90) if same(entry(x, n), entry(x, n + 1))} for x in range(540)]; b = [min(len(t ^ set(rng.choice(90, 15, replace=False).tolist())) for t in T) for _ in range(3000)]; print("random sets of 15 places, fewest wrong over the same starts:", min(b), "middle", np.median(b))
    e = entry(s, np.arange(90)); print("start", s, "| entry held by frames 0-89:", e.tolist(), "| corners:", "".join(str(C6[x % 6] + 1) for x in e))
    for v in (1, 0):
        P = raw(v); m = len(P) // 90 - 1; Y, N = [], []
        for d in range(1, 13):
            q = (((P[d:d + m * 90] - P[:m * 90]) ** 2).sum(1) <= 4).reshape(m, 90).mean(0); [(Y if same(entry(s, n), entry(s, n + d)) else N).append(float(q[n])) for n in range(90)]
        Y, N = np.array(Y), np.array(N); print(f"BREADTH {v}: called equal {len(Y)} pairs, share equal {Y.min():.2f} to {Y.max():.2f}, middle {np.median(Y):.2f} | not called {len(N)}, middle {np.median(N):.3f}, highest {N.max():.2f}, over the lowest of the first set {int((N > Y.min()).sum())}")
        Q = quads(v, s); print(f"  {len(Q)} groups; all four corners known {np.mean(~np.isnan(Q).any((1, 2))):.2f}; length of edges 12, 23, 34, 41 (middle):", [round(float(np.nanmedian(L(Q[:, i] - Q[:, (i + 1) % 4]))), 1) for i in range(4)])
        E = [(n, *edges(Q, n)) for n in range(1, 41)]
        for n, k, sh, o, w, c in E: t = eq(Q, n); i, j = np.unravel_index(t.argmax(), (4, 4)); print(f"   {n:3d} later: edge shared {sh:.3f} of {k} | opposite {o} : same-way {w} | highest equal corner {i+1} = {j+1}: {t.max():.2f}; same corner at most {np.diag(t).max():.2f}")
        sh = {x[0]: x[2] for x in E}; base = np.median([sh[n] for n in range(2, 41) if n not in (14, 15, 16, 17, 18, 30, 31, 32, 33, 34)]); print(f"  B1: 16: {sh[16]:.3f}, 15: {sh[15]:.3f}, 17: {sh[17]:.3f}, others {base:.3f}"); print("  equal corners 16 later (row: corner of the first, column: of the later)", eq(Q, 16).round(2).tolist()); print("  15 later", eq(Q, 15).round(2).tolist(), "\n  17 later", eq(Q, 17).round(2).tolist())
        print("  opposite edges at 16, first group's edge (row) with the later's (column):", E[15][5].tolist())
        f = np.flatnonzero(~np.isnan(Q[len(Q) // 2:]).any((1, 2)))[0] + len(Q) // 2; print("  40 groups from the middle:"); [print("   ", i, np.array2string(Q[i], separator=",").replace("\n", "")) for i in range(f, f + 40)]
