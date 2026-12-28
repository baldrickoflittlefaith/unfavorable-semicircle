"""Names size, block and method from the step profile alone.  python3 -B analysis/brill-small/size.py WORKFOLDER PICTURE..."""
import sys, os, numpy as np; sys.path.insert(0, "analysis/brill-small")
from model import *; from lib import public, luma
W = sys.argv[1]; T = np.load(W + "/bank.npy", mmap_mode=None); K = np.load(W + "/keys.npy"); M = list(METHODS)
def score(p): return T @ clean(p)[0].astype(np.float32)
say = lambda k: "%4d px, blocks %2d, %-8s place %2d" % (k[0], k[1], M[k[2]], k[3])
def axis(train, tests):
    s = score(train); i = int(s.argmax()); f = K[:, 0] / K[:, 1]; same = abs(f / f[i] - 1) < .001; o = f"{say(K[i])}  period {1000 / f[i]:.4f}  {s[i]:.3f}  other periods {s[~same].max():.3f}"
    # the best of each method and of each block at the same period
    o += "  | " + " ".join(f"{m[:4]} {s[same & (K[:, 2] == j)].max():.3f}" for j, m in enumerate(M)) + " | " + " ".join(f"B{b} {s[same & (K[:, 1] == b)].max():.3f}" if (same & (K[:, 1] == b)).any() else f"B{b} -" for b in BLOCKS)
    for t in tests: z = score(t); j = int(z.argmax()); o += f"\n        test: chosen {z[i]:.3f}, best {say(K[j])} {z[j]:.3f}; same period first: {bool(same[j])}; method {M[K[np.where(same)[0][z[same].argmax()]][2]]}, block {K[np.where(same)[0][z[same].argmax()]][1]}"
    return o
if __name__ == "__main__":
    for f in sys.argv[2:]:
        Y = luma(np.asarray(Image.open(f).convert("RGB")).astype(float)); print(os.path.basename(f))
        for n, y in (("columns", Y), ("rows", Y.T)): a, b = split(y); print("  %-8s" % n, axis(profile(a), [profile(t) for t in b]))
    if len(sys.argv) == 2:
        (B, kB), (L, kL), (N, kN) = public(); X = N.max(2); k = kN.copy(); X[:50][kL] = L.max(2)[kL]; k[:50] |= kL; X[:30][kB] = B.max(2)[kB]; k[:30] |= kB
        print("THE VIDEOS, rows 0 to 159, highest channel"); print("  columns ", axis(profile(X, 12, k), [])); print("  rows (160 only: the prediction for 1000 rows, cut)")
        p = profile(X.T, 12, k.T); Tc = clean(T[:, :159]); s = Tc @ clean(p)[0]; f = K[:, 0] / K[:, 1]; i = int(s.argmax()); print("    best", say(K[i]), "%.3f" % s[i]); [print("    best of period %.3f: %.3f, rank among all periods %d" % (1000 / q, s[abs(f / q - 1) < .001].max(), 1 + len({round(v, 1) for v in f[s > s[abs(f / q - 1) < .001].max()]}))) for q in (226.25,)]
