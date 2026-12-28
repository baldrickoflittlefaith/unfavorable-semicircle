"""Extra pictures without the thinnest averages (change 6).   PY -B analysis/undither/smoother.py WORK"""
import sys, json; sys.path.insert(0, "analysis/undither")
from figures import *; from engine import vote, BANK
P = panels.load()
for n in ("bottom left", "bottom right", "bottom right, bright dots", "strip, odd rows"):
    v = json.load(open(f"analysis/undither/settings-{f(n)}.json"))["chosen"]; p = P[n]; t = dens(vote(p["y"], len(p["C"]), 1., [(v[1], v[2])], [b for b in BANK if b[1] >= 2 or b[0] == b[1]])[0], p["C"])
    big(bright(t), 3, 3).save(O + f"{f(n)}-without-hatching.png", optimize=True)
