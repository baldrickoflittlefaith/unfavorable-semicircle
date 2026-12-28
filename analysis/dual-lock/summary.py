"""Rank LOCK on DUAL against the comparison sets.  python3 analysis/dual-lock/summary.py FOLDER_WITH_TSVS"""
import sys, os
import numpy as np
F = sys.argv[1] + "/"; rd = lambda n: [l.rstrip("\n").split("\t") for l in open(F + n)][1:] if os.path.exists(F + n) else []
def line(tag, v, G, sign=1):
    s = "";
    for g, x in G.items():
        x = np.array(x)
        if len(x): s += f" | {g}: n {len(x)}, mean {x.mean():.3f}, sd {x.std(ddof=1):.3f}, best {(sign * x).max() * sign:.3f}, LOCK is {sign * (v - x.mean()) / x.std(ddof=1):+.1f} sd, rank {1 + (sign * x > sign * v).sum()}"
    print(f"{tag:22s} {v:.3f}{s}")
def table(name, key, val, shape, dual="DUAL"):
    R = rd(name)
    for k in dict.fromkeys(tuple(r[i] for i in key) for r in R if r[0] == "LOCK" and r[shape] == dual):
        Q = [r for r in R if tuple(r[i] for i in key) == k]; v = [abs(float(r[val])) for r in Q if r[0] == "LOCK" and r[shape] == dual]
        if v: line(" ".join(k), v[0], {"A other pictures": [abs(float(r[val])) for r in Q if r[0][:2] == "A " and r[shape] == dual], "B scrambled LOCK": [abs(float(r[val])) for r in Q if r[0][:2] == "B " and r[shape] == dual], "C other shapes": [abs(float(r[val])) for r in Q if r[0] == "LOCK" and r[shape][:2] == "C "]})
print("FIRST TEST, every direction (refined)"); table("main.tsv", [2], 4, 1)
print("\nSECOND TEST, walls along the blue axis"); table("walls.tsv", [3, 2], 4, 1)
print("\nTHIRD TEST, with stretch and slant"); table("stretch.tsv", [2], 4, 1)
print("\nREVERSE, miss in levels (lower is better)"); R = rd("reverse.tsv")
for c in ("bright", "red", "green", "blue"):
    v = [float(r[2]) for r in R if r[0] == "LOCK" and r[1] == c]
    if v: line(c, v[0], {g: [float(r[2]) for r in R if r[0][:2] == g[:2] and r[1] == c] for g in ("A other pictures", "B scrambled LOCK")}, -1)
print("\nPLANTED, first test (refined, best kind)")
R = rd("planted.tsv"); best = {}
for r in R: best[r[1], r[0]] = max(best.get((r[1], r[0]), (0,)), (abs(float(r[4])), r[2]))
for k, v in best.items(): print("  ", *k, "%.3f" % v[0], v[1])
print("\nPLANTED, third test")
for r in rd("stretch-planted.tsv"): print("  ", r[1], r[0], r[2], r[4])
