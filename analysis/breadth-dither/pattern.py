"""P1 to P5 and G1 on BREADTH.   nice PYTHON -B analysis/breadth-dither/pattern.py > analysis/breadth-dither/pattern.txt   (from the project folder)"""
import sys; sys.path.insert(0, "analysis/breadth-dither"); from stats import *
rng = np.random.default_rng(1); r3 = lambda v: [round(float(x), 3) for x in v]; NM = "red yellow green cyan blue magenta unchanged".split()
X = np.full(H0.shape, -1); X[H0 >= 0] = rng.permutation(H0[H0 >= 0])
for nm, H in (("BREADTH", H0), ("control, pixels shuffled", X)):
    print(nm); print(" P1 columns", r3(p1(H)[:5]), "rows", r3(p1(H)[5:])); print(" P2 one-number changes over chance: along the row, down", r3(p2(H))); print(" P3 smaller of the two halves, standard errors:", {k: round(v, 1) for k, v in p3(H).items()}); print(" P4 peaks over neighbours above 2:", {k: round(v, 2) for k, v in p4(H).items() if v > 2}, "highest", round(max(p4(H).values()), 2)); print(" P5 windows without red, without unchanged:", r3(p5(H)))
s, n = share(np.isin(H0, (0, 1, 5)), H0 >= 0); u, _ = share(H0 == 6, H0 >= 0); nr, nu = (s < .5) & (n > 24.5), (u < .5) & (n > 24.5)
for zn, z in (("all", np.ones(H0.shape, bool)), ("no red", nr & ~nu), ("no unchanged", nu & ~nr), ("both present", ~nr & ~nu)):
    for dn, a, b, za in (("next in the row", H0[:, :-1], H0[:, 1:], z[:, :-1]), ("next down", H0[:-1], H0[1:], z[:-1]), ("two down", H0[:-2], H0[2:], z[:-2])):
        T = table(np.where(za, a, -1), b); print(f"{zn}, {dn}: pixels {int(T.sum())}, percent of each row"); [print("   ", NM[i].ljust(10), (100 * T[i] / max(T[i].sum(), 1)).round().astype(int).tolist()) for i in range(7)]
def chains(H):
    out = []
    for y, r in enumerate(H):
        c = []
        for v in r:
            if v < 0: out.append((y, c)); c = []
            elif not c or c[-1] != v: c.append(int(v))
        out.append((y, c))
    return [(y, c) for y, c in out if len(c) > 1]
def seen(C, k=5):
    A = {tuple(c[i:i + k]) for y, c in C if y >= 64 for i in range(len(c) - k + 1)}; A |= {t[::-1] for t in A}; B = [tuple(c[i:i + k]) for y, c in C if y < 64 for i in range(len(c) - k + 1)]; return float(np.mean([t in A for t in B]))
C = chains(H0); T = np.zeros((7, 7)); [np.add.at(T, (c[:-1], c[1:]), 1) for _, c in C]; Q = T.cumsum(1) / T.sum(1, keepdims=True)
def draw():
    o = []
    for y, c in C:
        d = [c[0]]
        for _ in c[1:]: d.append(int(np.searchsorted(Q[d[-1]], rng.random())))
        o.append((y, d))
    return o
v = seen(C); w = [seen(draw()) for _ in range(20)]; print(f"G1 chains of 5 runs seen again in the other half: {v:.3f}; drawn from the next-state table {np.mean(w):.3f}, standard deviation {np.std(w):.4f}; ratio {v / np.mean(w):.2f}")
