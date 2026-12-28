"""Writes out, for every unit that went beyond the photographs, the pieces that have to be read by eye: of the reading that passes most, its first and its best piece; and the best piece of all.
python3 -B analysis/colour-text/eye.py PIECES.so real.tsv natural.tsv"""
import sys, csv, numpy as np
from lib import *; from units import with_columns
R=lambda p:[x for x in csv.DictReader(open(p,encoding="utf-8"),delimiter="\t",quoting=csv.QUOTE_NONE) if x["copy"]=="itself"]
S,M="worse half passing","margin of the best piece"; n=R(sys.argv[3]); ls=max(float(x[S]) for x in n); lm=max(float(x[M]) for x in n)
want={(x["video"],x["unit"]) for x in R(sys.argv[2]) if (float(x[S])>ls or float(x[M])>lm) and not any(k in x["video"] for k in ("azo","neo","diff"))}; X,L,H=engine(sys.argv[1],np.random.default_rng(11)); print(len(want),"units")
for v,u,a,m in with_columns():
    if (v,u) not in want: continue
    q=score(X,a,m); print("==",v,"|",u)
    for k,w in ((q["best"],"most, first piece"),(q["best"],"most, best piece"),(q["margin"],"best piece of all")):
        if k["np"]==0 or (w[:4]=="most" and k["share"]==0): continue
        T,W=text(a,m,k,q["names"]); p=k["first"] if "first" in w else k["bestpiece"]; s="".join("_" if c==256 else chr(c) if 32<=c<127 else "\\n" if c==10 else "\\r" if c==13 else "·" for c in (T[p*W:(p+1)*W][::-1] if k["dir"] else T[p*W:(p+1)*W]))
        print("  %-18s %s"%(w+":",s))
