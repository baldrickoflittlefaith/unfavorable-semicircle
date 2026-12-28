"""Deletes every pair of faces from the ten and compares with the open box. python -B box4_match.py WORK/cages.json WORK/open4.json"""
import sys, json, itertools; from match import *; from collections import Counter
T = target(33, 2); D = json.load(open(sys.argv[2])); res = Counter(); tot = 0; tn = name(T); n = 0; best = Counter()
for k, runs in D.items():
    for F in runs:
        tot += 1
        for p in itertools.combinations(range(10), 2):
            G = [f for x, f in enumerate(F) if x not in p]; n += 1
            for d, X in (("", G), (" | turned over", flip(G))):
                if name(X) == tn: res[(k, p, d)] += 1
print("candidates %d (ways to extrude x pairs deleted), lists compared %d, two directions" % (len(D) * 45, n)); from math import comb
for (k, p, d), c in res.most_common(): print("  FULL 8 of 8 in %d of %d runs (%.1f%%) | %s, faces %d and %d deleted%s" % (c, len(D[k]), 100 * c / len(D[k]), k, *p, d))
if not res: print("  no FULL")
for k in D: print("   ", k, "different lists:", len({str(name(F)) for F in D[k]}))
