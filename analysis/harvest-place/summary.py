"""python summary.py LOW : S of every cell against the marks of CHECKS.txt."""
import sys, glob, collections
from lib import *
L = sys.argv[1]; K = {l.split("\t")[0]: l.split("\t") for l in open(HERE + "/cells.tsv").read().split("\n")[1:] if l}
R = collections.defaultdict(list)
for f in sorted(glob.glob(HERE + "/fits-%s-*.tsv" % L)):
    for l in open(f): t = l.rstrip().split("\t"); R[t[0]].append((t[1], t[2], int(t[8])) + tuple(float(t[i]) for i in (3, 4, 5, 6, 7, 9, 10)))   # map, half, mirrored, search, fit, held, scale, turn, east, south
S = {c: max(r[5] for r in v) for c, v in R.items()}; con = np.array([S[c] for c in S if K[c][1] == "control"]); m, d = con.mean(), con.std(ddof=1)
def agree(v):
    n = 0; best = None
    for a in v:
        for b in v:
            if a[1] == "left" and b[1] == "right" and a[2] == b[2]:
                t = abs(a[7] - b[7]); t = min(t, 360 - t)
                if abs(np.log(a[6] / b[6])) < .05 and t <= 3 and np.hypot(a[8] - b[8], a[9] - b[9]) <= 15 * a[6]:
                    n += 1; z = (min(a[5], b[5]), a, b); best = z if best is None or z[0] > best[0] else best
    return n, best
print("%d cells: %d claim, %d wider region, %d controls. Tries per cell the same." % (len(S), *[sum(K[c][1] == k for c in S) for k in ("claim", "wider", "control")]))
print("Controls: mean S %.3f, standard deviation %.3f, 95%% below %.3f, highest %.3f. Mark for CONFIRMED: %.3f" % (m, d, np.quantile(con, .95), con.max(), m + 6 * d))
for k in ("claim", "wider"):
    for c in sorted((c for c in S if K[c][1] == k), key=lambda c: -S[c]): print("%s %s %s N %s W: S %.3f, %+.1f deviations, above %.0f%% of the controls" % (k, c, K[c][2], K[c][3][1:], S[c], (S[c] - m) / d, 100 * (con < S[c]).mean()))
for h in ("white", "black"):
    q = {c: max(r[5] for r in v if r[0] == h) for c, v in R.items()}; z = np.array([q[c] for c in q if K[c][1] == "control"]); print("map %s alone: controls 95%% below %.3f, highest %.3f;" % (h, np.quantile(z, .95), z.max()), ", ".join("%s %.3f" % (c, q[c]) for c in q if K[c][1] == "claim"))
print("Highest ten:"); 
for c in sorted(S, key=lambda c: -S[c])[:10]:
    b = max(R[c], key=lambda r: r[5]); print("  %s (%s) S %.3f, map %s fitted on %s, %.1f m per pixel, turn %.1f, mirrored %d; fits of the two halves that agree: %d" % (c, K[c][1], S[c], b[0], b[1], b[6], b[7], b[2], agree(R[c])[0]))
print("Cells where a fit on the left and one on the right agree:")
for c in S:
    n, b = agree(R[c])
    if n: print("  %s (%s): %d pairs; best pair: lower held-out likeness %.3f, %.1f m per pixel, turn %.1f, mirrored %d, %.0f m east %.0f m south, maps %s and %s" % (c, K[c][1], n, b[0], b[1][6], b[1][7], b[1][2], b[1][8], b[1][9], b[1][0], b[2][0]))
