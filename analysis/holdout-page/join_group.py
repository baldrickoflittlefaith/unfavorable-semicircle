"""join_group.py LETTERS.npz KEY.npy KINDS.npz BYTES.npz KERNEL.npy|ours : test 1c of CHECKS-source.txt. As join_wave.py, but every rival start has its groups of four values in step with the end of X, so that only the wave can tell the true next noise from the others."""
import sys, numpy as np, join_wave as J
A, B0, L, G, I, nm, W = J.A, J.B0, J.L, J.G, J.I, J.nm, J.W; P = 35.28; AL = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"; g = np.random.default_rng(3)
num = {q: (q if J.OURS else (AL.index(nm[q]) if nm[q] in AL else None)) for q in G}
# place of a group's start in each noise, counted from its first sample: one unbroken cut (one_cut.py), length 44,106.165
def start(k): return np.floor(k*44106.165+.35) if not J.OURS else np.round(k*44106.16)
a0 = min(G, key=lambda q: 99 if num[q] is None else num[q]); c0 = J.grid[a0]+start(num[a0])
grp = {q: (c0-start(num[q])) % P for q in G if num[q] is not None}
print("largest distance between the place of the values as measured and as given by one cut: %.2f samples" % max(abs(J.wrap(grp[q]-J.grid[q], J.ST)) for q in grp))
pr = sorted([(x, y) for x in grp for y in grp if num[y] == num[x]+1], key=lambda p: num[p[0]])
def join(x, y, b):
    """the end of x against the wave of y from its sample b on"""
    return J.fit(A[x][B0[x]+L[x]-W:B0[x]+L[x]], A[y][B0[y]+b:B0[y]+b+W], J.grid[x]-L[x], 0)[0]
T, U = [], []
for x, y in pr:
    gx = (grp[x]-L[x]) % P; R = []; oth = [q for q in grp if q not in (x, y)]
    while len(R) < 400:
        q = oth[g.integers(len(oth))]; b = 200+int(g.integers(43000))
        if abs(J.wrap(grp[q]-b-gx, P)) < .15: R.append(join(x, q, b))
    R = np.array(R); t = join(x, y, 0); T.append(np.mean(R <= t)); U.append(np.mean(R <= join(x, y, 35))); print("%s -> %s  miss %6.1f, rivals: median %6.1f; share as good or better %.3f; begun one group late: %.3f" % (nm[x], nm[y], t, np.median(R), T[-1], U[-1]), flush=True)
z = g.random((100000, len(pr))).mean(1); print("mean share: %.3f; begun one group late %.3f; luck 0.50, lowest 0.1 %% %.3f. Pairs under 0.05: %d of %d, late %d" % (np.mean(T), np.mean(U), np.quantile(z, .001), sum(np.array(T) < .05), len(T), sum(np.array(U) < .05)))
