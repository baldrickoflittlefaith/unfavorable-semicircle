"""Was the picture outlined after the square was copied to the corners?   ... seam.py PICTURE"""
from common import *
from scipy.ndimage import maximum_filter
f = open(OUT + "seam.txt", "w"); rng = np.random.default_rng(7)
def say(*a): print(*a); print(*a, file=f)
r, c = np.mgrid[-200:200, -200:200]; n = abs(r) + abs(c); side = np.where(r < 0, np.where(c < 0, 0, 1), np.where(c < 0, 2, 3)); N = ["upper left", "upper right", "lower left", "lower right"]
at = lambda a, y, x: a[(r + y) % 512, (c + x) % 512]
CY, CX = 511, 511; my, mx = 255, 255; C, M = at(lit, CY, CX), at(lit, my, mx); q = [(n == d) & (abs(r) > 2) & (abs(c) > 2) for d in range(140, 162)]
say("the corner square, middle at row and column 511; its copy source at 255. Share of pixels lit in one and not in the other, by |row| + |column| from the middle")
for t, new in (("lit at the corners, not in the middle", C & ~M), ("lit in the middle, not at the corners", M & ~C)):
    say(t); say("  distance   " + " ".join(f"{d:5d}" for d in range(140, 162)))
    for s in range(4): say(f"  {N[s]:11s}" + " ".join(f"{new[k & (side == s)].mean():5.2f}" for k in q))
def score(x, s):
    v = np.array([x[(n == d) & (side == s) & (abs(r) > 2) & (abs(c) > 2)].mean() for d in range(144, 153)]); return v[5:].max(), v[:5].max()      # 149-152 against 144-148
for s in range(4): a, b = score(C & ~M, s); say(f"  {N[s]}: best line at 149 to 152 {a:.3f}, best of 144 to 148 {b:.3f}, ratio {a / max(b, 1e-9):.2f}")
ok = [score(C & ~M, s)[0] >= 2 * score(C & ~M, s)[1] for s in range(4)]; k = [0] * 5
for _ in range(200):
    y, x = rng.integers(0, 512, 2); A, B = at(lit, y, x), at(lit, y + 256, x + 256); h = sum(score(A & ~B, s)[0] >= 2 * score(A & ~B, s)[1] for s in range(4)); k[h] += 1
say(f"sides that pass (twice the best line further in): {sum(ok)} of 4; at 200 random places, places with 0, 1, 2, 3, 4 sides: {k}")
quiet = ~maximum_filter(np.where(abs(n - 150.5) > 2.6, C, False) | np.where(n <= 148, M, False), 13)
for s in range(4):
    w = np.isin(n, (150, 151)) & (side == s); inn = maximum_filter(np.where(n < 148, C, False), 7); out = maximum_filter(np.where(n > 153, C, False), 7)
    say(f"  {N[s]}: lit along 150 and 151: nothing lit within 6 pixels {C[w & quiet].mean() if (w & quiet).any() else float('nan'):.3f} of {(w & quiet).sum()}; elsewhere {C[w & ~quiet].mean():.3f} of {(w & ~quiet).sum()}")
G, H = at(g, CY, CX), at(g, my, mx); i = n < 146; lab = lambda a: np.digitize(a, (30, 150, 230)); T = np.zeros((4, 4), int); np.add.at(T, (lab(H[i]), lab(G[i])), 1)
say("levels inside the square. Rows: middle copy dark, about 105, about 201, 255; columns: the same pixel in the corner copy"); say(T)
for nme, y0, y1 in (("inner, under 100", 0, 100), ("outer, 100 to 145", 100, 146)): j = (n >= y0) & (n < y1); T = np.zeros((4, 4), int); np.add.at(T, (lab(H[j]), lab(G[j])), 1); say(nme); say(T)
