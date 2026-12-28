"""python wave_summary.py > wave.txt   Run in WORK (list.tsv, wave.tsv)."""
import collections
NM={};DU={}
for l in open("list.tsv"): q=l.rstrip("\n").split("\t"); NM[q[0]]=q[4].split("/")[-1][:40]; DU[q[0]]=float(q[1])
R=[(k,c,p,float(q),d,float(s),float(t)) for k,c,p,q,d,s,t in (l.rstrip("\n").split("\t") for l in open("wave.tsv")) if p!="silent"]; HV="f37feab9"; al={l.split("\t")[0] for l in open("wave.tsv")}
print("soundtracks %d, %.1f hours, silent %d"%(len(al),sum(DU[k] for k in al)/3600,len(al-{r[0] for r in R})))
bk=collections.defaultdict(float)
for r in R:
    if r[4]=="b": h=(r[0],r[2].split("@")[0]); bk[h]=max(bk[h],r[5])
for nm in ("mid","early","late"):
    U=[r for r in R if r[2].startswith(nm)]; print(nm)
    for hv in (0,1):
        for d in "fb": v=sorted((r for r in U if r[4]==d and (r[0]==HV)==bool(hv)),key=lambda r:-r[5]); print("  ",("elsewhere","in HARVEST")[hv],{"f":"forwards","b":"backwards"}[d],[("%.3f"%r[5],NM[r[0]][:24],r[1],r[2],"x%g"%r[3],round(r[6],1)) for r in v[:4]])
    G=collections.defaultdict(list); o=[]
    for r in U: G[r[0],r[1],r[3],r[4]].append((r[6]-(1 if r[4]=="f" else -1)*float(r[2].split("@")[1])/r[3],float(r[2].split("@")[1]),r[5],r[6]))
    for g,v in G.items():
        for a in v:
            m=[b for b in v if abs(b[0]-a[0])<.004]
            if len({round(b[3],2) for b in m})>1: o.append((len(m),min(sorted((b[2] for b in m),reverse=True)[:2]),g,len(v),a[0])); break
    for d in "fb":
        w=[x for x in o if x[2][3]==d]; ok=[x for x in w if x[1]>1.3*bk[x[2][0],nm]]; print("   places in line within 4 ms, %s: %d; of them two pieces over 1.3 times that soundtrack's best backwards score: %d"%({"f":"forwards","b":"backwards"}[d],len(w),len(ok))); [print("      ",x[0],"of",x[3],"weaker of the best two %.3f"%x[1],NM[x[2][0]],x[2][1:3],"at %.2f s"%x[4]) for x in sorted(ok,key=lambda x:-x[1])[:6]]; [print("       (under the mark)",x[0],"of",x[3],"%.3f"%x[1],NM[x[2][0]],x[2][1:3]) for x in sorted(w,key=lambda x:-x[1])[:3] if x not in ok]
