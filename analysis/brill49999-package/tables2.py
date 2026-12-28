"""TEST T2 of CHECKS.txt: order of the rows in the first package's tables, BRILL 49999 against the noise of 150399; then where the match begins and ends.
usage, from the project folder: tables2.py NOISE.pkl WORK"""
import sys, pickle, numpy as np
noise, W = sys.argv[1:3]; sys.argv = ["x", noise, W, "-"]; sys.dont_write_bytecode = True; sys.path.insert(0, "analysis/brill49999-package")
import waves as Q
d = pickle.load(open(noise, "rb")); v = Q.v; a = [r["a"] for k, r in d.items() if k.startswith("fa8ce465")][0][1600:, 0].astype(float); c, _ = Q.tobytes(a, "alaw"); g = 1132; rng = np.random.default_rng(4)
for nm, o, w, n in (("imports, rows of 28", 4592, 28, 52), ("exports, rows of 68", 6048, 68, 169)):
    C = c[o:o + n * w].reshape(n, w); B = v[g + o:g + o + n * w].reshape(n, w); C = C - C.mean(0); B = B - B.mean(0); r = lambda p, q: float((p * q).sum() / np.sqrt((p * p).sum() * (q * q).sum()))
    sh = max(r(C[rng.permutation(n)], B) for _ in range(1000)); lag = max(max(r(C[k:], B[:n - k]), r(C[:n - k], B[k:])) for k in range(1, min(41, n - 5)))
    print(f"{nm}: true order {r(C, B):.3f}; 1,000 shuffled orders, highest {sh:.3f}; moved by whole rows, highest {lag:.3f}; upside down {r(C[::-1], B):.3f}")
fc = Q.flat(c); fv = Q.flat(v); L = 1200
print("blocks of 1,200 along the file: position in the noise, clock, score in line, score in line over the spread of the scores within 3,000 places")
for k in list(range(0, len(c) - L, L * 12)) + list(range(256800, len(c) - 300, 300)):
    t = fc[k:k + L]; s = fv[max(0, g + k - 3000):g + k + 3000 + len(t)]; r = Q.ncc(s, t); j = g + k - max(0, g + k - 3000)
    if j < len(r): print(f"{k:7d} 0:{Q.start + (g + k) / 2400:07.3f} {r[j]:.3f} {r[j] / r.std():5.1f} sd, rank {int((r > r[j]).sum()) + 1} of {len(r)}; loudness of the noise {a[k:k + L].std():.3f}")
