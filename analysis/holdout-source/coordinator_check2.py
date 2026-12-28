"""Do the noises for l and n fit a public Blueprint package at the distance that the alphabet foretells (677 bytes)?
Rows of 330 bytes from points.tsv are laid at every byte of FILE; then all distances from -3,000 to 3,000 are compared.
Run: nice python3 -B analysis/holdout-source/coordinator_check2.py FILE > coordinator_check2.txt"""
import numpy as np, sys
P = np.full(10900, np.nan); N = 330
for l in open("analysis/holdout-source/points.tsv"):
    if l[0] != "#": k, v = l.split(); P[int(k)] = float(v)
b = np.fromfile(sys.argv[1], "i1").astype(float); W = np.lib.stride_tricks.sliding_window_view(b, N)
def curve(q):
    q = np.where(np.isfinite(q), q, np.nanmean(q)); q = q - q.mean(); o = []
    for i in range(0, len(W), 200000): w = W[i:i + 200000]; s = w.std(1) * np.sqrt(N); o.append(np.where(s > 70, (w @ q) / np.maximum(s, 1) / np.sqrt(q @ q), 0))
    return np.concatenate(o)
l, n = curve(P[3729:4059]), curve(P[4406:4736]); print("best likeness: l %.3f, n %.3f; backwards l %.3f, n %.3f" % (l.max(), n.max(), curve(P[3729:4059][::-1]).max(), curve(P[4406:4736][::-1]).max()))
c = []
for d in range(-3000, 3001):
    if d: a, e = (l[:-d], n[d:]) if d > 0 else (l[-d:], n[:d]); c.append((int(((a > .95) & (e > .95)).sum()), round(float(np.minimum(a, e).max()), 3), d))
print("places over 0.95: l %d, n %d" % ((l > .95).sum(), (n > .95).sum())); print("distance: places where both reach 0.95"); [print("  %5d: %d" % (d, k)) for k, _, d in sorted(c, reverse=True)[:5]]
