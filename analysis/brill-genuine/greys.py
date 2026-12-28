"""Tests 3 to 5.  python3 -B analysis/brill-genuine/greys.py > analysis/brill-genuine/greys.txt"""
import sys; sys.path.insert(0, "analysis/brill-genuine")
from lib import *; from scipy.stats import spearmanr; from scipy.ndimage import uniform_filter
G = np.array([5, 13, 26, 44, 49, 54, 66, 76.5, 81.5, 85, 97, 113.5, 121, 129, 142, 160, 165, 183, 199, 254]); n = len(G); P = posted()
def table(P):
    C, Ln, side = np.zeros((n, n)), np.zeros((n, n)), np.zeros(n)
    for x in (luma(P), luma(P).T):
        w = np.lib.stride_tricks.sliding_window_view(x, 3, axis=1); mu = w.mean(2); g = np.abs(mu[..., None] - G).argmin(2); ok = (np.ptp(w, 2) < 12) & (np.abs(mu - G[g]) < 2.5)
        side += np.bincount(g[ok], minlength=n); a, b = slice(None, -5), slice(5, None); q = ok[:, a] & ok[:, b] & (g[:, a] != g[:, b]); i, j = g[:, a][q], g[:, b][q]
        mid = np.minimum(x[:, 3:-4], x[:, 4:-3])[:, :q.shape[1]][q]; line = mid < np.minimum(G[i], G[j]) - 10; np.add.at(C, (i, j), 1); np.add.at(Ln, (i, j), line)
    return C + C.T, Ln + Ln.T, side
def compare(name, A, B, show=False):
    (CA, LA, sA), (CB, LB, sB) = A, B; u = np.flatnonzero((sA >= .01 * sA.sum()) & (sB >= .01 * sB.sum())); iu = [(i, j) for a, i in enumerate(u) for j in u[a + 1:]]; use = lambda C: C[np.ix_(u, u)]
    def ratio(C): c = use(C); p = c.sum(1) / c.sum(); return c / c.sum() / np.outer(p, p)
    rA, rB = ratio(CA), ratio(CB); t = np.triu_indices(len(u), 1); a, b = rA[t], rB[t]; rho = spearmanr(a, b)[0]; zero = a < .001; rng = np.random.default_rng(1)
    nul = [spearmanr(a, rB[np.ix_(p, p)][t])[0] for p in (rng.permutation(len(u)) for _ in range(1000))]
    print("%s\n  3b greys used %s; pairs %d, likeness of contacts %.2f (greys exchanged at random: highest of 1000 %.2f); never touching above: %d pairs, of these under a fifth of the expected below: %d" % (name, [float(x) for x in G[u]], len(a), rho, max(nul), zero.sum(), (b[zero] < .2).sum()))
    d = [(G[i], G[j], LA[i, j] / CA[i, j], LB[i, j] / CB[i, j], int(CA[i, j]), int(CB[i, j])) for i in range(n) for j in range(i + 1, n) if CA[i, j] >= 30 and CB[i, j] >= 30 and G[i] >= 40]
    print("  4 lines: %d pairs, likeness %.2f" % (len(d), spearmanr([x[2] for x in d], [x[3] for x in d])[0]))
    if show:
        for x in d: print("     %5.1f | %5.1f   share with a line above %.2f, below %.2f   (borders %d, %d)" % x)
        print("     contacts as share of the expected, above then below:"); [print("      %5.1f" % G[u[i]], " ".join("%5.2f/%-5.2f" % (rA[i, j], rB[i, j]) for j in range(len(u)))) for i in range(len(u))]
Y = luma(P); m = uniform_filter(Y, 5); ev = (uniform_filter(Y ** 2, 5) - m * m < 9) & (np.ptp(P, 2) < 16)
print("3a even patches of value 20 to 130 within 2 of a public grey (seen before the mark)")
for nm, s in (("rows 0-157", slice(0, 158)), ("rows 162-999", slice(162, 1000))): x = m[s][ev[s]]; x = x[(x > 20) & (x < 130)]; f = lambda d: (np.abs(x[:, None] - G - d).min(1) < 2).mean(); print("  %s: %d patches, share %.3f; list moved by 3 to 8 up or down: %.3f to %.3f" % (nm, len(x), f(0), min(f(d) for d in (*range(-8, -2), *range(3, 9))), max(f(d) for d in (*range(-8, -2), *range(3, 9)))))
A = table(P[:160]); compare("THE COPY OF 2022, rows 160 to 999 against rows 0 to 159", A, table(P[160:]), True)
o = np.asarray(Image.open("analysis/forgery-test/OUR-RECONSTRUCTION-brill-not-original.png").convert("RGB")).astype(float)[-1000:]; compare("K2, this project's forgery", A, table(jpeg(o)[160:])); compare("K3, patchwork", A, table(np.asarray(Image.open("analysis/brill-genuine/OUR-PATCHWORK-not-original.jpg")).astype(float)[160:]))
print("5 SEAM: share of upright borders (brightness step over 12, 4 rows long) that go on within 1 column in the next 4 rows")
def go(Y):
    e = np.abs(np.diff(Y, axis=1)) > 12; v = np.array([e[r:r + 4].all(0) for r in range(len(e) - 3)]); w = v | np.pad(v, ((0, 0), (1, 0)))[:, :-1] | np.pad(v, ((0, 0), (0, 1)))[:, 1:]
    return np.array([(v[r - 4] & w[r]).sum() / max(v[r - 4].sum(), 1) for r in range(100, 900)]), v
for nm, y in (("the copy", Y), ("K2", luma(jpeg(o)))): s, v = go(y); print("  %s: at row 160 %.3f of %d borders; rows 100 to 899: middle %.3f, middle 95%% %.3f to %.3f, rank %d of 800" % (nm, s[60], v[156].sum(), np.median(s), *np.percentile(s, [2.5, 97.5]), (s < s[60]).sum() + 1))
