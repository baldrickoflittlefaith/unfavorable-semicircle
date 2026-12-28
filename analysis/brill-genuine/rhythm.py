"""Tests 1 and 2.  python3 -B analysis/brill-genuine/rhythm.py > analysis/brill-genuine/rhythm.txt"""
import sys; sys.path.insert(0, "analysis/brill-genuine")
from lib import *
F, T = .22671, 12; P = posted(); (B, kB), (L, kL), (N, kN) = public(); top = N.copy(); k = kN.copy()
for x, q in ((L, kL), (B, kB)): n = len(x); top[:n][q] = x[q]; k[:n] |= q
top[~k] = P[:160][~k]; bands = [(160 + 140 * i, 300 + 140 * i) for i in range(6)]
CP, RP = 174, 64
def test(name, Y, show=True):
    low = Y[160:]; c, r = steps(low, 1, T), steps(low, 0, T); zc, pc = wave(c, F); zr, pr = wave(r, F, 160)
    bc = [wave(steps(Y[a:b], 1, T), F) for a, b in bands]; br = [wave(steps(Y[a:b], 0, T), F, a) for a, b in bands]
    ic, ir = sum(abs(turn(p, CP)) <= 60 for _, p in bc), sum(abs(turn(p, RP)) <= 60 for _, p in br)
    fs = np.arange(.03, .48, 2e-4); ok = np.array([min(abs(f * 8 - round(f * 8)) / 8, 9) > .004 and abs(f * 17.647 - round(f * 17.647)) / 17.647 > .004 for f in fs]); hc, hr = (max(wave(v, f)[0] for f in fs[ok]) for v in (c, r))
    m = [zc >= 6 and abs(turn(pc, CP)) <= 30, zr >= 6 and abs(turn(pr, RP)) <= 30, ic >= 5 and ir >= 5, zc > hc and zr > hr]
    s = lambda v, first: wave(v, .5)[0] * np.sign(v[(1 - first) % 2::2].mean() - v[first % 2::2].mean())
    p2 = [s(c, 0), s(r, 160)]; b2 = [sum(s(steps(Y[a:b], ax, T), 0 if ax else a) > 0 for a, b in bands) for ax in (1, 0)]
    if show:
        print("%s\n  1 columns %.1f at %+.0f degrees from the expected, rows %.1f at %+.0f; highest elsewhere %.1f, %.1f; bands in place %d, %d of 6 | marks 1a-1d: %s" % (name, zc, turn(pc, CP), zr, turn(pr, RP), hc, hr, ic, ir, ["met" if x else "MISSED" for x in m]))
        print("    bands, columns:", " ".join("%.1f/%+.0f" % (z, turn(p, CP)) for z, p in bc), "| rows:", " ".join("%.1f/%+.0f" % (z, turn(p, RP)) for z, p in br)); print("  2 pairs of two: columns %+.1f, rows %+.1f; bands with the right sign %d, %d of 6" % (*p2, *b2))
    return m, zc, zr, turn(pc, CP), turn(pr, RP), p2
test("THE COPY OF 2022, rows 160 to 999", luma(P))
im = np.asarray(Image.open("analysis/forgery-test/OUR-RECONSTRUCTION-brill-not-original.png").convert("RGB")).astype(float)[-1000:]; print("\n(K2: likeness of its rows 0-159 with the copy %.3f, so its label is cut off rightly)" % cor(luma(im[:160]), luma(P[:160])))
test("K2, this project's forgery, saved as JPEG", luma(jpeg(im)))
print("\nK4, the copy moved (saved again as JPEG after moving)")
for d in (1, 2, 3, 5, 8, 11, 16): x = test(f"  moved by {d} rows and columns", luma(jpeg(np.roll(P, (d, d), (0, 1)))), d == 1); print("  moved %2d: columns %.1f at %+.0f, rows %.1f at %+.0f, pairs %+.1f %+.1f" % (d, *[x[i] for i in (1, 3, 2, 4)], *x[5]))
def cut(e):   # least-cost path down the rows of e
    c = e.copy()
    for i in range(1, len(c)): a = np.pad(c[i - 1], 1, constant_values=1e18); c[i] += np.minimum(np.minimum(a[:-2], a[1:-1]), a[2:])
    p = [int(c[-1].argmin())]
    for i in range(len(c) - 2, -1, -1): j = p[-1]; lo = max(j - 1, 0); p.append(lo + int(c[i][lo:j + 2].argmin()))
    return np.array(p[::-1])
def quilt(rng, S=40, O=8):
    big = np.zeros((1000 + S, 1000 + S, 3)); big[:160, :1000] = top; y = 160 - O
    while y < 1000:
        x = 0
        while x < 1000:
            best = None
            for _ in range(60):
                a, b = rng.integers(0, 160 - S + 1), rng.integers(0, 1000 - S + 1); q = top[a:a + S, b:b + S]; e = ((q[:O] - big[y:y + O, x:x + S]) ** 2).sum()
                if x: e += ((q[O:, :O] - big[y + O:y + S, x:x + O]) ** 2).sum()
                if best is None or e < best[0]: best = (e, q)
            q = best[1]; w = np.ones((S, S), bool); e = ((q[:O] - big[y:y + O, x:x + S]) ** 2).sum(2).T; p = cut(e); w[:O] &= np.arange(O)[:, None] >= p[None]
            if x: p = cut(((q[:, :O] - big[y:y + S, x:x + O]) ** 2).sum(2)); w[:, :O] &= np.arange(O)[None] >= p[:, None]
            big[y:y + S, x:x + S][w] = q[w]; x += S - O
        y += S - O
    return big[:1000, :1000]
rng = np.random.default_rng(5); print("\nK3, patches of the public rows at random places, 20 pictures"); R = []
for i in range(20):
    q = jpeg(quilt(rng)); R.append(test("K3, the first", luma(q), i == 0))
    if i == 0: Image.fromarray(q.astype(np.uint8)).save("analysis/brill-genuine/OUR-PATCHWORK-not-original.jpg", quality=80)
    print("  %2d: columns %.1f at %+.0f, rows %.1f at %+.0f, pairs %+.1f %+.1f, marks met %s" % (i, *[R[-1][j] for j in (1, 3, 2, 4)], *R[-1][5], [int(x) for x in R[-1][0]]))
print("  1a met by %d, 1b by %d, all of test 1 by %d of 20" % (sum(r[0][0] for r in R), sum(r[0][1] for r in R), sum(all(r[0]) for r in R)))
