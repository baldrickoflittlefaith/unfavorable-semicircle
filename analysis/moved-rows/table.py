"The table of all pictures by the marks.   PY -B analysis/moved-rows/table.py WORK > .../table.txt"
import sys, pickle; sys.path.insert(0, "analysis/moved-rows")
from engine import *; from pictures import THIRD, load
D = pickle.load(open(sys.argv[1] + "/all.pkl", "rb")); P = load(); n0 = {}
print("picture | side | result | setting | likeness unmoved, found, smooth | z found over smooth, found over unmoved | planted shifts found of up to 5, 10, 25, 60 | course of the smooth path")
for (n, side), r in D.items():
    o = r["real"]; q = o[best(o)]; f = [M for M in (5, 10, 25, 60) if r[M][best(r[M])]["cls"] == "MOVED"]; c = "MOVED by the first marks" if q["cls"] == "MOVED" else "slow only" if q["cls"] == "SLOW" else "not moved" if 10 in f else "could not see"; e = q["smooth"][0]; e = e - e[0]
    if c == "slow only" and 10 not in f: c += ", shifts of 10 not found"
    third = n in THIRD; n0[third, side, c] = n0.get((third, side, c), 0) + 1
    print(f"{n}{' (third channel)' if third else ''} | {side} | {c} | {best(o)} | {q['L0']:.3f}, {q['Lf']:.3f}, {q['Ls']:.3f} | {q['zfs']:.1f}, {q['zf0']:.1f} | {', '.join(map(str, f)) or 'none'} |", ", ".join(str(int(e[int(i * (len(e) - 1))])) for i in (0, .25, .5, .75, 1)) if q["cls"] == "SLOW" else "")
print(len(D), "tests;", n0)
