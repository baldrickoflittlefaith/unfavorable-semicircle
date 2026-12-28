"""Question 2: how near each kind of file comes to DIAGONAL's statistics.   python3 nearest.py STATS.tsv... > nearest.txt   (distance in logs of A to D, 0 = alike)"""
import sys, collections, statistics as st
R = [r for f in sys.argv[1:] for r in (l.rstrip("\n").split("\t") for l in open(f)) if len(r) == 16]; d = collections.defaultdict(list)
for r in R: d[r[0], r[3]].append(r)
print("%d windows of %d files; windows like DIAGONAL in all points: %d" % (len(R), len({r[2] for r in R}), sum(r[15] == "1" for r in R)))
print("windows with ##. groups on 3.5% of the values or more:", dict(collections.Counter(r[0] for r in R if float(r[7]) >= .035)))
for k, v in sorted(d.items()): x = [float(r[14]) for r in v]; print("%-10s %-24s files %4d, windows %4d; distance: nearest %.2f, middle %.2f" % (*k, len({r[2] for r in v}), len(v), min(x), st.median(x)))
print("nearest windows (kind, set, number, reading, start, distance, A, B, C, D, E, F, G):")
for r in sorted(R, key=lambda r: float(r[14]))[:15]: print("  ", *r[:5], r[14], *r[7:14])
