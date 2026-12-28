"""Marks of 3c on the search at 8 to 32 times slower.  LOOPS=workfolder python -B summary_slow.py >> step3.txt"""
import os,collections as C,numpy as np; W=os.environ["LOOPS"]+"/"; N={l.split("\t")[0]:l.rstrip("\n").split("/")[-1][:24] for l in open(W+"slow.tsv")}; R=[l.rstrip("\n").split("\t") for l in open(W+"loud_slow.tsv")]; R=[(r[0],r[1],r[2],float(r[3]),int(r[4]),float(r[5]),float(r[6]),float(r[7])) for r in R]
own=lambda k:"FOND" in N[k] or k.startswith("ctl"); U=[r for r in R if not own(r[0])]; print("\n3c again, passage slowed 8 to 32 times: %d soundtracks of 300 s or more"%len({r[0] for r in U}))
for g in ("mid","low"):
    b=max((r for r in U if r[4]==1 and r[2]==g),key=lambda r:r[5]); f=sorted((r for r in U if r[4]==0 and r[2]==g),key=lambda r:-r[5]); print("  %s: best backwards %.3f (%s); forwards over it: %d; highest: "%(g,b[5],N[b[0]],sum(r[5]>b[5] for r in f))+" | ".join("%.3f %s piece %.0f s x%.2f at %.0f s"%(r[5],N[r[0]],r[3],r[7],r[6]) for r in f[:5]))
    l=[r for r in f if "LOCUS" in N[r[0]] or "ROOT" in N[r[0]]]; print("     highest in LOCUS and ROOT: "+(" | ".join("%.3f %s x%.2f"%(r[5],N[r[0]],r[7]) for r in l[:3]) or "none"))
for k in sorted({r[0] for r in R if r[0].startswith("ctl")}):
    for g in ("mid","low"):
        v=[r for r in R if r[0]==k and r[2]==g and r[4]==0]; q=float(k[5:]); ok=[r for r in v if abs(r[7]/q-1)<.021]
        if v: m=max(v,key=lambda r:r[5]); print("  CONTROL %s %s: best %.3f at x%.2f; %d pieces at the right speed, best %.3f"%(k,g,m[5],m[7],len({r[3] for r in ok}),max([r[5] for r in ok] or [0])))
