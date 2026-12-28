#!/usr/bin/env python3
"""The verdict rule of CHECKS.txt on the lines of head_to_head.py:  python3 -B analysis/lee-gray-2/verdict.py FILE [FILE ...]"""
import collections, re, sys
D_HI, D_LO, S_MIN, C_MAX, K_MAX = .003, -.003, .973, 3.0, 12


def verdict(l):
    m = re.search(r"rect ([\d.]+) ellipse ([\d.]+) D (\S+) C (\S+) (\S+) K (\d+)", l)
    a, b, d, ca, cb, k = map(float, m.groups())
    if k > K_MAX or max(a, b) < S_MIN: return "neither", d
    if d > D_HI and ca <= C_MAX: return "rectangles", d
    if d < D_LO and cb <= C_MAX: return "ellipses", d
    return "neither", d


for f in sys.argv[1:]:
    n = collections.defaultdict(collections.Counter); D = collections.defaultdict(list)
    for l in open(f):
        if " D " in l: g = re.split(r" \d+ rect ", l)[0]; v, d = verdict(l); n[g][v] += 1; D[g].append(d)
    print(f)
    for g in n: print(f"  {g}: {dict(n[g])} | D {min(D[g]):+.4f} to {max(D[g]):+.4f}, second highest {sorted(D[g])[-2:][0]:+.4f}, second lowest {sorted(D[g])[:2][-1]:+.4f}")
