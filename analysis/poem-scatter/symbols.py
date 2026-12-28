"""symbols.py SCRATCH   Section 1b/1c: can the symbols of two and three bytes be named?   Run after read_page.py. python3 -B, numpy only."""
import sys, numpy as np, collections, unicodedata
sys.path.insert(0, "analysis/poem-page"); from read_one import characters
Z = np.load(sys.argv[1] + "/levels.npz"); C = ("FEND 12", "FOND", "MAX TEND"); V = np.array([Z[n] for n in C]); wt = np.array([1 / Z[n + " sd"] ** 2 for n in C])
X = np.average(V, axis=0, weights=wt); page = characters(np.where(np.median(V, 0) != 32, np.median(V, 0), 32))
two = np.array([i for i in page.values() if 150 <= X[i] < 212]); three = np.array([i for i in page.values() if X[i] >= 212])
print("two-byte symbols %d, three-byte %d" % (len(two), len(three)))
for name, idx in (("first of three", three), ("second of three", three + 1), ("third of three", three + 2), ("first of two", two), ("second of two", two + 1)): print("  %-16s mean of copies %s, average %.2f, sd %.2f, from %.1f to %.1f" % (name, np.round(V[:, idx].mean(1), 2), X[idx].mean(), X[idx].std(), X[idx].min(), X[idx].max()))
for anchor in (225, 226, 227):
    W = np.array([v + np.clip(v - 126, 0, None) * (anchor - v[three].mean()) / (v[three].mean() - 126) for v in V]); Y = np.average(W, axis=0, weights=wt); f = Y[two]; follow = np.r_[Y[two + 1], Y[three + 1], Y[three + 2]]
    res = lambda q: np.abs(q - np.round(q)).mean()
    print("\nanchor %d: first bytes of two: mean %.2f; histogram in tenths %s" % (anchor, f.mean(), sorted(collections.Counter(np.round(f).astype(int).tolist()).items())))
    print("  mean distance from a whole number (0.25 = no information): first %.3f, following %.3f" % (res(f), res(follow))); print("  following bytes %.1f to %.1f; within 128-191 +/- 1: %.1f%%" % (follow.min(), follow.max(), 100 * ((follow > 127) & (follow < 192)).mean()))
    print("  second of three:", sorted(collections.Counter(np.round(Y[three + 1]).astype(int).tolist()).items())); print("  third of three:", sorted(collections.Counter(np.round(Y[three + 2]).astype(int).tolist()).items()))
print("\nAFTER (change D): last bytes as measured, against the 17 three-byte characters of Windows-1252"); S = {bytes([k]).decode("cp1252"): k for k in range(128, 160) if k not in (129, 141, 143, 144, 157)}; W3 = {tuple(c.encode()): c for c in S if len(c.encode()) == 3}
got = collections.Counter((round(X[i + 1] + 3), round(X[i + 2])) for i in three); print("  Windows-1252:", "".join(W3.values())); [print("  second byte + 3 = %d, last byte %d: %d times, %s" % (*k, v, W3.get((226, *k), "not in the set"))) for k, v in sorted(got.items())]
import math; print("  chance that seven different last bytes after 128 are all among its 15 of 64: %.1e; that the two others are the right one of 64: %.1e" % (math.comb(15, 7) / math.comb(64, 7), 1 / 64 ** 2))
print("  against it: two-byte symbols whose last byte is measured below 127.5, which no such character has: %d of %d" % (sum(X[two + 1] < 127.5), len(two)))
