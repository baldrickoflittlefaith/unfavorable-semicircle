"""Independent check that HOLDOUT's bytes are of an Unreal Blueprint package.
points.py measured its joining curve on points 3,760 to 4,880 with one public package. Only points OUTSIDE 3,700 to 4,950 are used here.
Rows of 120 points are laid at every byte of FILES (signed). Rivals: each row backwards, and the same rows on files of other kinds.
Mark, set before the first run: in Blueprints at least a third of the rows reach 0.90 and at least five times as many as backwards; in other files no more than backwards.
Run: nice python3 -B analysis/holdout-source/coordinator_check.py FILE..."""
import sys, os, numpy as np
from scipy.signal import fftconvolve
P = np.full(10900, np.nan)
for l in open("analysis/holdout-source/points.tsv"):
    if l[0] != "#": k, v = l.split(); P[int(k)] = float(v)
N = 120; rows = [(a, P[a:a + N]) for a in range(0, 10780, N) if (a + N < 3700 or a > 4950) and np.isfinite(P[a:a + N]).all() and P[a:a + N].std() > 8]
print("rows outside the measured stretch:", len(rows))
def best(b, q):
    q = q - q.mean(); c = fftconvolve(b, q[::-1], "valid"); s = np.r_[0, np.cumsum(b)]; s2 = np.r_[0, np.cumsum(b * b)]
    v = (s2[N:] - s2[:-N]) - (s[N:] - s[:-N]) ** 2 / N; r = np.where(v > N * 64, c / np.sqrt(np.maximum(v, 1) * (q @ q)), 0); return r.max(), int(r.argmax())
for f in sys.argv[1:]:
    b = np.fromfile(f, "i1").astype(float)[:1_500_000]; F = [best(b, q) for _, q in rows]; B = [best(b, q[::-1]) for _, q in rows]
    t, u = np.array([x[0] for x in F]), np.array([x[0] for x in B]); g = [(a, o) for (a, _), (r, o) in zip(rows, F) if r >= .9]
    up = np.mean([o2 > o1 for (_, o1), (_, o2) in zip(g, g[1:])]) if len(g) > 2 else np.nan
    print(f"{os.path.basename(f)[:40]:40s} {len(b):8d} bytes | 0.90 reached: {(t >= .9).mean():.0%}, backwards {(u >= .9).mean():.0%} | middle best {np.median(t):.2f}, backwards {np.median(u):.2f} | next row further on in the file: {up:.0%}")
