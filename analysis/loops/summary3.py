"""Marks of step 3 on the rows of passage.py and loudness.py.  LOOPS=workfolder python -B summary3.py > step3.txt"""
import os,sys,collections as C,numpy as np; W=os.environ["LOOPS"]+"/"; N={}
for f in ("list.tsv","short.tsv","ctl3.tsv"):
    if os.path.exists(W+f):
        for l in open(W+f): r=l.rstrip("\n").split("\t"); N[r[0]]=r[4].split("/")[-1][:30]
own=lambda k:"FOND" in N[k]
def rows(f): return [(r[0],r[1],r[2],float(r[3]),float(r[4]),int(r[5]),float(r[6]),float(r[7])) for r in (l.rstrip("\n").split("\t") for l in open(W+f) if l[0]!="#")]
def judge(R,title):
    print("\n"+title,": %d soundtracks compared"%len({r[0] for r in R})); G=C.defaultdict(list)
    for r in R: G[r[2],r[3]].append(r)
    allb=0; leads=[]; matches=[]; best=[]
    for g,v in G.items():
        u=[r for r in v if not own(r[0])]; b=max([abs(r[6]) for r in u if r[5]] or [9]); f=[r for r in u if not r[5]]
        if not f: continue
        t=max(f,key=lambda r:abs(r[6])); best.append((abs(t[6])/b,abs(t[6]),b,g,N[t[0]],t[1],t[4],t[7])); q=1; ld=[r for r in f if abs(r[6])>b]; leads+=[(g,N[r[0]],r[1],round(abs(r[6]),3),r[4],r[7],"backwards best %.3f"%b) for r in ld]; H=C.defaultdict(list)
        for r in f:
            if abs(r[6])>1.3*b: H[r[0],r[1]].append(r)
        for k,w in H.items():
            for x in w:
                for y in w:
                    if y[4]>x[4] and abs((y[7]-x[7])-(y[4]-x[4])*g[1])<.002*max(1,g[1]): matches.append((g,N[k[0]],k[1],x[4],y[4],round(x[6],3)))
    print(" highest scores by step:"); [print("   %s x%.4f: %.3f, best backwards %.3f   %s %s, piece at %.1f s, place %.1f s"%(x[3][0],x[3][1],x[1],x[2],x[4],x[5],x[6],x[7])) for x in sorted(best,reverse=True)[:12]]
    print(" leads (over the best backwards score of the same step): %d"%len(leads)); [print("   ",x) for x in sorted(leads,key=lambda x:-x[3])[:25]]; print(" MATCHES: %d"%len(matches)); [print("   ",x) for x in matches[:20]]
    o=[r for r in R if own(r[0]) and not r[5]]; print(" FOND itself: highest %.3f"%max([abs(r[6]) for r in o] or [0]))
if os.path.exists(W+"ps_all.tsv"): judge(rows("ps_all.tsv"),"3a, 3b, soundtracks of 20 s or more")
if os.path.exists(W+"ps_short.tsv"): judge(rows("ps_short.tsv"),"3a, shorter soundtracks")
R=rows("ps_ctl2.tsv"); print("\nCONTROLS, FOND played by us:")
for k in sorted({r[0] for r in R}): v=[r for r in R if r[0]==k]; a=max((r for r in v if not r[5]),key=lambda r:abs(r[6])); print("   %s: %.3f at x%.4f; best backwards %.3f"%(k,abs(a[6]),a[3],max([abs(r[6]) for r in v if r[5]] or [0])))
for f,k,t in (("ps_harvest.tsv","f37feab9","a passage of HARVEST in HARVEST"),("ps_delock.tsv","638dfa2d","DELOCK overloaded by us in DELOCK"),("ps_redloc.tsv","f37feab9","REDLOC in HARVEST")):
    v=[r for r in rows(f) if r[0]==k]; print("  ",t,"|",", ".join("%s: %.3f x%.4f (backwards %.3f)"%(s,abs(a[6]),a[3],max([abs(r[6]) for r in v if r[2]==s and r[5]] or [0])) for s in sorted({r[2] for r in v}) for a in [max((r for r in v if r[2]==s and not r[5]),key=lambda r:abs(r[6]))]))
if os.path.exists(W+"loud.tsv"):
    R=[l.rstrip("\n").split("\t") for l in open(W+"loud.tsv")]; R=[(r[0],r[1],r[2],float(r[3]),int(r[4]),float(r[5]),float(r[6]),float(r[7])) for r in R]; U=[r for r in R if not own(r[0]) and not r[0].startswith("ctl3")]; print("\n3c, loudness by pitch, 1/8 to 8 times: %d soundtracks"%len({r[0] for r in U}))
    for g in ("mid","low"):
        b=max(r[5] for r in U if r[4]==1 and r[2]==g); f=sorted((r for r in U if r[4]==0 and r[2]==g),key=lambda r:-r[5]); print("  %s: best backwards %.3f; over it forwards: %d; highest:"%(g,b,len({r[0] for r in f if r[5]>b}))," | ".join("%.3f %s %s piece %.0f s x%.2f at %.0f s"%(r[5],N[r[0]][:22],r[1],r[3],r[7],r[6]) for r in f[:6]))
    def lines(R):
        G=C.defaultdict(list); o=[]
        for r in R: G[r[0],r[1],r[2]].append(r)
        for k,v in G.items():
            m=[]
            for x in v:
                h={}
                for y in v:
                    if abs(y[7]/x[7]-1)<=.021 and abs((y[6]-x[6])-(1 if x[4]==0 else -1)*(y[3]-x[3])*x[7])<=1+.02*abs(y[3]-x[3])*x[7]: h[round(y[3]/10)]=y
                m=max(m,list(h.values()),key=len)
            o.append((len(m),k,round(m[0][7],3),round(float(np.mean([y[5] for y in m])),3)))
        return sorted(o,key=lambda x:(-x[0],-x[3]))
    for d in (0,1): print("  pieces on one line,","backwards:" if d else "forwards:",[(a,N[k[0]][:22],k[1:],q,s) for a,k,q,s in lines([r for r in U if r[4]==d])[:6]])
    print("  CONTROLS:"); [print("     %s: %d pieces on one line at x%.3f, mean %.3f"%(k[0]+" "+k[2],a,q,s)) for a,k,q,s in lines([r for r in R if r[4]==0 and (r[0].startswith("ctl3") or own(r[0]))])]
