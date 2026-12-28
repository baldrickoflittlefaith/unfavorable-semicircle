"""python speed_summary.py LIST speed.tsv > speed.txt"""
import sys,collections,numpy as np; NM={}
for l in open(sys.argv[1]): r=l.rstrip("\n").split("\t"); NM[r[0]]=r[4].split("/")[-1][:40]
R=[]
for f in sys.argv[2:]:
    for l in open(f): k,c,g,p,d,s,t,q=l.rstrip("\n").split("\t"); R.append((k,c,g,p,d,float(s),float(t),float(q)))
HV="f37feab9"; U=[r for r in R if r[0]!=HV and not r[0].startswith("ctl") and not r[3].startswith("control")]; print("soundtracks",len({r[0] for r in R if not r[0].startswith('ctl')}))
for g in ("mid","low"):
    V={d:sorted((r for r in U if r[2]==g and r[4]==d),key=lambda r:-r[5]) for d in "fb"}; print("range %s: best forwards %s | best backwards %s"%(g,"; ".join("%.3f %s %s x%.2f"%(r[5],NM[r[0]][:22],r[3],r[7]) for r in V["f"][:6]),"; ".join("%.3f %s %s x%.2f"%(r[5],NM[r[0]][:22],r[3],r[7]) for r in V["b"][:6]))); print("   forwards over the best backwards: %d; backwards over the best forwards: %d"%(sum(r[5]>V["b"][0][5] for r in V["f"]),sum(r[5]>V["f"][0][5] for r in V["b"])))
def lines(rows):
    G=collections.defaultdict(list); o=[]
    for r in rows: nm,t=r[3].split("@"); G[r[0],r[1],r[2],nm,r[4]].append((float(t),r[6],r[7],r[5]))
    for g,v in G.items():
        b=[]
        for i in range(len(v)):
            q=v[i][2]; s=1 if g[4]=="f" else -1; m=[u for u in v if abs(u[2]/q-1)<.021 and abs((u[1]-v[i][1])-s*(u[0]-v[i][0])/q)<1+.02*abs(u[0]-v[i][0])/q]; b=max(b,m,key=len)
        o.append((len(b),g,len(v),b))
    return sorted(o,key=lambda x:(-x[0],-np.mean([u[3] for u in x[3]])))
for d in "fb": L=[l for l in lines([r for r in U if r[4]==d])]; print("%s: pieces agreeing on one line: "%("forwards" if d=="f" else "backwards")+", ".join("%d pieces %d times"%q for q in sorted(collections.Counter(l[0] for l in L).items()))); [print("    %d of %d"%(l[0],l[2]),NM[l[1][0]],l[1][1:],l[3]) for l in L if l[0]>=(3 if d=="f" and l[1][3]!="long" else 4)]
print("CONTROL DELOCK pieces:"); [print("    %d of %d"%(l[0],l[2]),NM[l[1][0]],l[1][1:],l[3]) for l in lines([r for r in R if r[3].startswith("control") and "DELOCK" not in NM.get(r[0],"DELOCK") and r[4]=="f" and not r[0].startswith("ctl")])[:4]]
for d in "fb":
    v=sorted((r for r in R if r[3].startswith("control") and r[4]==d and "DELOCK" not in NM.get(r[0],"DELOCK")),key=lambda r:-r[5])[:6]; print("    best",d,[(round(r[5],3),NM[r[0]][:20],r[3],r[6],r[7]) for r in v])
mx=max(r[5] for r in U if r[4]=="b"); print("CONTROL single plays from HARVEST, played by us at other speeds (highest backwards score elsewhere %.3f)"%mx)
for k in sorted({r[0] for r in R if r[0].startswith("ctl")},key=lambda k:float(k[3:])):
    q=float(k[3:]); o=[]
    for g in ("mid","low"):
        v=[r for r in R if r[0]==k and r[2]==g and r[4]=="f" and not r[3].startswith("control")]; ok=[r for r in v if abs(r[7]/q-1)<.021]
        if v: b=max(v,key=lambda r:r[5]); o.append("%s: best %.3f %s at speed %.2f; %d pieces at the right speed, %d of them over the luck, best %.3f"%(g,b[5],b[3],b[7],len(ok),sum(r[5]>mx for r in ok),max([r[5] for r in ok] or [0])))
    print("   speed %s: "%k[3:]+" | ".join(o))
