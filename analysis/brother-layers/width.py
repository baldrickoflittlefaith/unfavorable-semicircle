"""Layer 511 wide, whole picture 511 wide, or a drawing at 45 degrees?  CHECKS.txt, part 2 and tests d) and e).   In the project folder:
OMP_NUM_THREADS=1 nice -n 15 python3 -B analysis/brother-layers/width.py > analysis/brother-layers/width.txt"""
import sys, numpy as np
sys.path[:0] = ["analysis/brother-layers"]
from lean import picture, prepare, ground
import lines as old
I = picture(); g = I.mean(2); A = prepare(g); f = A.ravel(); lit = g > 10; r = np.random.default_rng(4)
print("d) SPECKLE: likeness of a pixel with the one N colours later, by squares of 32 x 32 pixels")
thr = old.threshold(I); near = np.zeros((512, 512), bool)
for sg in (1, -1):
    for t, c, s, z, n in old.lines(g, thr, sg):
        for k in range(64): x = int(round(c - s * k)); x = x if sg > 0 else 511 - x; near[int(t) + k, np.arange(x - 8, x + 9) % 512] = True
SQ = [(a, b) for a in range(0, 512, 32) for b in range(0, 512, 32)]; share = {q: (g[q[0]:q[0] + 32, q[1]:q[1] + 32] > 40).mean() for q in SQ}
speck = [q for q in SQ if .15 <= share[q] <= .70]; clean = [q for q in speck if not near[q[0]:q[0] + 32, q[1]:q[1] + 32].any()]
free = [q for q in speck if near[q[0]:q[0] + 32, q[1]:q[1] + 32].mean() <= .25]
N = [1, 2, 509, 510, 511, 512, 513, 514, 515, 1020, 1021, 1022, 1023, 1024, 1025, 1026, 1027, 1028]
def sums(q):
    i = (np.arange(q[0], q[0] + 32)[:, None] * 512 + np.arange(q[1], q[1] + 32)).ravel(); o = []
    for n in N: j = i[i + n < 262144]; o.append((f[j] * f[j + n]).sum() / max(1, len(j)))
    return np.r_[(f[i] ** 2).mean(), o]
def like(T): m = T.sum(0); return m[1:] / m[0]
for nm, U in (("squares of the marks (no line within 8 pixels)", clean), ("squares with at most a quarter near a line", free), ("all speckled squares", speck)):
    if len(U) < 5: print(f"   {nm}: {len(U)} squares, not read"); continue
    T = np.array([sums(q) for q in U]); z = like(T); d = dict(zip(N, z)); B = np.array([like(T[r.integers(len(T), size=len(T))]) for _ in range(1000)]); k = {n: j for j, n in enumerate(N)}
    print(f"   {nm}: {len(U)}"); print("     beside 1: %.3f, 2: %.3f | next row" % (d[1], d[2]), {n: round(float(d[n]), 3) for n in N[2:9]}, "| two rows", {n: round(float(d[n]), 3) for n in N[9:]})
    for W in (511, 512, 513): x = B[:, k[W - 1]] - B[:, k[W + 1]]; print(f"     width {W}: lower left minus lower right {d[W - 1] - d[W + 1]:+.3f} +- {x.std():.3f}; below minus beside {d[W] - d[1]:+.3f} +- {(B[:, k[W]] - B[:, 0]).std():.3f}")
print("a) EDGES: 12 pixels along the line on either side of the cut, likeness at row steps -6 to 8")
ST = np.arange(-6, 9)
def edge(a, sg):
    """sg 1: leaves at the left in row y, comes in at the right in row y + step; -1: leaves at the right, comes in at the left"""
    a = a if sg > 0 else a[:, ::-1]; y = np.arange(512); m = np.arange(12); u = a[(y[:, None] - m) % 512, m].mean(1); v = a[(y[:, None] + m) % 512, 511 - m].mean(1)
    return np.array([np.corrcoef(u, np.roll(v, -s))[0, 1] for s in ST])
def planted(kind, sg, n):
    """kind 0: lines of a layer 512 - sg wide, 1: lines of a tiled square picture. 1 pixel wide, 20 to 100 rows, n in all"""
    o = ground(I, r); c = I.reshape(-1, 3); c = c[c.mean(1) > 10]
    for _ in range(n):
        m = r.integers(20, 101); y0 = r.integers(-50, 512); x0 = r.integers(512); y = y0 + np.arange(m)
        if kind: x = (x0 - sg * np.arange(m)) % 512
        else: i = y0 * 512 + x0 + (512 - sg) * np.arange(m); y, x = i // 512, i % 512
        k = (y >= 0) & (y < 512) & (r.random(m) < .8); o[y[k], x[k]] = c[r.integers(len(c), size=k.sum())]
    return prepare(o.mean(2))
for sg, L, T, nm in ((1, 0, 1, '"/"'), (-1, 2, 1, '"\\"')):
    e = edge(A, sg); print(f"   {nm} BROTHER:", dict(zip(ST.tolist(), e.round(3).tolist())), "| layer step", L, "tiled step", T, "| best step", int(ST[e.argmax()]))
    for n in (60, 150, 300, 600):
        z = [[edge(planted(k, sg, n), sg) for _ in range(40)] for k in (0, 1)]; h = [np.mean([(x[ST == (T if k else L)] > x[ST == (L if k else T)])[0] for x in z[k]]) for k in (0, 1)]; print(f"      {n} planted lines: layer named rightly {h[0]:.2f}, tiled {h[1]:.2f}; likeness at the right step {np.mean([x[ST == L][0] for x in z[0]]):.2f}, {np.mean([x[ST == T][0] for x in z[1]]):.2f}", flush=True)
print("e) HORIZONTAL LINES at the cut: share lit in the last 24 and the first 24 pixels, less the rows above and below. Likeness of the two lists at row steps -4 to 4 (0: same row; 1: next row)")
h = lit.astype(float); h = h - (np.roll(h, 1, 0) + np.roll(h, -1, 0)) / 2
for w in (12, 24, 48): print(f"   {w} pixels:", dict(zip(range(-4, 5), [round(float(np.corrcoef(h[:, -w:].mean(1), np.roll(h[:, :w].mean(1), -s))[0, 1]), 3) for s in range(-4, 5)])))
u, v = h[:, -24:].mean(1), h[:, :24].mean(1); print("   rows with over 0.4 at the right:", [(int(i), round(float(u[i]), 2)) for i in np.flatnonzero(u > .4)], "| at the left:", [(int(i), round(float(v[i]), 2)) for i in np.flatnonzero(v > .4)])
print("   the same at other cuts, where the row goes on (24 pixels, steps -1 0 1):", {c: [round(float(np.corrcoef(h[:, c - 24:c].mean(1), np.roll(h[:, c:c + 24].mean(1), -s))[0, 1]), 2) for s in (-1, 0, 1)] for c in range(64, 512, 64)})
