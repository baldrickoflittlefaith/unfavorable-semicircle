"""table.py OUT : all methods in one table, from the saved results; below it, AFTER the verdicts and not part of the rule, the same with the controls beside strongly cut-off wave (+245, +246, +257) left out."""
import sys, numpy as np; OUT = sys.argv[1]; COUNT = "A56fold1 A56fold2 B2 B3 B6 B8 B10 B11 B12 B13 B14 B15 B16 B17 B18 B19".split(); N = "A56fold1 A56fold2 A56both A64fold1 A64fold2 A64both A8fold1 A8fold2 A8both".split()+["B%d" % i for i in range(1, 20)]
C = {"M": [(159, 210)], "A": [(160, 209), (161, 209)], "J": [(161, 208)]}
def rank(e, H, off):
    mu = H.mean(0)*off; d = H-mu; k = len(H)-off; ci = np.linalg.inv(d.T@d/k); q = {n: min(np.sqrt((e-mu-c)@ci@(e-mu-c)) for c in v) for n, v in C.items()}; o = sorted(q, key=q.get); t = ((e-mu)[0]-160-(e-mu)[1]+209)/2; return " ".join("%s %.1f" % (n, q[n]) for n in o), t, np.sqrt((((d[:, 0]-d[:, 1])/2)**2).sum()/k)
print("M 17 March 2017, A April 2016, J June 2015; distance from the reading in errors, nearest first; t: -1 March, 0 April, +1 June. * counts for the rule"); L = []
for n in N:
    q = np.load(OUT+"/res_%s.npz" % n); r = [rank(q[a], q["H"], o) for a in ("one", "al") for o in (1, 0)]; L.append((n, r)); print("%-9s%s " % (n, "*" if n in COUNT else " ")+" | ".join("%s (t %+.2f+-%.2f)" % x for x in r))
from collections import Counter
for nm, S in (("all", L), ("counting", [x for x in L if x[0] in COUNT])): print("%s: first place in %d verdicts:" % (nm, 4*len(S)), Counter(x[0][0] for _, r in S for x in r), "order:", Counter(x[0][0]+x[0].split()[2]+x[0].split()[4] for _, r in S for x in r))
print("columns: AppReadiness mean off, not off; all records mean off, not off\n\nAFTERWARDS: without +245, +246, +257 (model there over 256)"); keep = [0, 3, 4, 5, 7, 8, 9, 10]
for n in N:
    if n in COUNT: q = np.load(OUT+"/res_%s.npz" % n); print("%-9s " % n+" | ".join("t %+.2f+-%.2f" % rank(q[a], q["H"][keep], 1)[1:] for a in ("one", "al")), " by place, mean off (head, list, head S, list S):", " ".join("%+.2f" % (((m-q["H"][keep].mean(0))[0]-160-(m-q["H"][keep].mean(0))[1]+209)/2) for m in q["MM"]))
