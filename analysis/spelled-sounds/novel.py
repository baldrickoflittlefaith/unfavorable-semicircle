"""novel.py LIST PIECE OUT.tsv : how much of a channel is NOT a repeat?  TORCHPYTHON -B
For each candidate: the common length m of short returns is taken from RECUR.tsv; stretches of 6 m (at least 0.6 s) laid end to end over the channel, each compared with everything BEFORE it. Heard before = likeness 0.5 or more. FREE PIECES = time not heard before / m: the number of pieces whose order is not dictated by a loop. A text needs 300 or more, and few kinds."""
import sys, collections, numpy as np
from recur import *
L = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(P/"analysis/side-difference/list.tsv")}; C = collections.defaultdict(list)
for l in open(sys.argv[1]):
    r = l.split("\t")
    if float(r[6]) >= .15 and float(r[4]) >= 15: C[r[0], r[2]].append((float(r[6]), float(r[8])))
o = open(sys.argv[2], "a"); done = {tuple(l.split("\t")[:2]) for l in open(sys.argv[2])}
for (i, nm), v in C.items():
    if (i, nm) in done: continue
    q = L[i]; pt = nm.split(" "); a, d = (0, None) if len(pt) == 1 else ((int(pt[1].split("/")[0])-1)*7200, 7200); x = load(q[-1], min(2, int(q[2])), a, d); y = whiten(x[:, 1 if pt[0] == "R" else 0]); m = max(.1, max(v)[1]); T = int(max(.6, min(12, 6*m))*R); pos = np.arange(0, len(y)-T, T); e = np.array([np.sqrt(np.mean(y[p:p+T].astype("f4")**2)) for p in pos]); loud = e > .05*np.median(e[e > 0]); pos = pos[loud]; pos = pos if len(pos) < 1500 else pos[:1500]; old = []
    for k in range(0, len(pos), 48):
        h, _ = search(y, list(pos[k:k+48]), T, .5); old += [bool((w < p-.25*R).any()) for p, (w, _) in zip(pos[k:k+48], h)]
    old = np.array(old); f = (~old).sum()*T/R; tot = len(pos)*T/R; o.write("%s\t%s\t%.0f\t%.2f\t%.2f\t%.2f\t%.0f\t%s\n" % (i, nm, tot, m, T/R, old.mean(), f/m, q[-1].split("/")[-1][:50])); o.flush()
