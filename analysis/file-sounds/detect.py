"""detect.py WORK : the fixed marks on the real files that realfiles.py turned into sound."""
import sys, collections, numpy as np; from judge import *
W = sys.argv[1]; n = collections.defaultdict(lambda: [0]*5); m = collections.defaultdict(list)
for l in open(W+"/real.tsv"):
    i, d, c, k, f = l.rstrip("\n").split("\t"); D = np.load(f"{W}/r/{i}.npz"); b = i.split("_")[-1]; T = list(tests(D, "left", .3)) if "tones_left" in D.files else []; q = [x for t, Q in T for x in Q]
    p = any(passes(x, .1) for x in q); r = any(passes(x, .1, 3, 1e-3) for x in q); w = steady(D, "left", .3, .003) if T else None; v = n[k, b]; v[0] += 1; v[1] += p; v[2] += (not p) and bool(w); v[3] += (not p) and (not w) and r
    if p or w: m[k, b].append((w[0] if w else sorted({round(float(44100*z if t != "tones" else 44100/z)) for t, Q in T for x in Q if passes(x, .1) for z in x["which"]})[:9]))
for (k, b), v in n.items(): print(f"{k}, {b}-bit: {v[0]} files, pass {v[1]}, one width {v[2]}, nearly {v[3]}, nothing {v[0]-v[1]-v[2]-v[3]} | widths", m[k, b])
t = np.sum(list(n.values()), 0); print("all:", t[:4])
