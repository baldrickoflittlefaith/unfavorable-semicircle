"""python wave_summary.py LIST wave0.tsv wave1.tsv > wave.txt"""
import sys,collections; NM={}; DU={}
for l in open(sys.argv[1]): r=l.rstrip("\n").split("\t"); NM[r[0]]=r[4].split("/")[-1][:44]; DU[r[0]]=float(r[1])
R=[l.rstrip("\n").split("\t") for f in sys.argv[2:] for l in open(f)]; ids={r[0] for r in R}; sil={r[0] for r in R if r[2]=="silent"}; print("soundtracks searched %d (%.1f hours), of them silent %d"%(len(ids),sum(DU[i] for i in ids)/3600,len(sil)))
R=[(k,c,p,float(q),d,float(s),float(t)) for k,c,p,q,d,s,t in R if p!="silent"]; HV="f37feab9"; con=lambda p:p.startswith("control"); U=[r for r in R if r[0]!=HV and not con(r[2])]
def line(rows):
    """pieces of one recording at one speed in one soundtrack whose places are in line: the piece's own place in the recording / speed against place found"""
    G=collections.defaultdict(list)
    for r in rows: nm,t=r[2].split("@"); G[r[0],r[1],nm,r[3],r[4]].append((r[6]-(1 if r[4]=="f" else -1)*float(t)/r[3],float(t),r[5],r[6]))
    o=[]
    for g,v in G.items():
        v.sort()
        for i in range(len(v)-1):
            if v[i+1][0]-v[i][0]<.004 and v[i+1][3]!=v[i][3]: o.append((g,v[i],v[i+1]))
    return o
for part,sel in (("every soundtrack",lambda r:True),("DEPTH",lambda r:"DEPTH" in NM[r[0]])):
    for q in (1,1.6,2,2.0503,2.205,4.41,8.82,9.6):
        V={d:sorted((r for r in U if r[3]==q and r[4]==d and sel(r)),key=lambda r:-r[5]) for d in "fb"}
        if V["f"]: print("%-16s speed %-5g best forwards %.3f %s %s %s %.1f s | best backwards %.3f %s %s | forwards over the best backwards: %d of %d | next forwards %s"%(part,q,V["f"][0][5],NM[V["f"][0][0]],*V["f"][0][1:3],V["f"][0][6],V["b"][0][5],NM[V["b"][0][0]],V["b"][0][2],sum(r[5]>V["b"][0][5] for r in V["f"]),len(V["f"])," ".join("%.3f"%r[5] for r in V["f"][1:5])))
b1=max(r[5] for r in U if r[4]=="b"); print("highest backwards score anywhere %.3f"%b1)
L=line(U); print("pairs of pieces in line within 4 ms, whatever their score: forwards %d, backwards %d; best weaker score of a pair: forwards %.3f, backwards %.3f"%(sum(g[4]=="f" for g,_,_ in L),sum(g[4]=="b" for g,_,_ in L),*[max([min(a[2],b[2]) for g,a,b in L if g[4]==d] or [0]) for d in "fb"]))
for g,a,b in sorted(L,key=lambda q:-min(q[1][2],q[2][2]))[:12]: print("   ",NM[g[0]],g[1:],"pieces at %.0f and %.0f s, scores %.3f %.3f, found at %.2f and %.2f s"%(a[1],b[1],a[2],b[2],a[3],b[3]))
print("CONTROL HARVEST itself:"); H=[r for r in R if r[0]==HV and not con(r[2])]; print("   speed 1: forwards %d pieces, lowest %.3f, middle %.3f; backwards highest %.3f; other speeds highest %.3f"%(sum(r[3]==1 and r[4]=="f" for r in H),min([r[5] for r in H if r[3]==1 and r[4]=="f"] or [0]),(lambda v:v[len(v)//2])(sorted([r[5] for r in H if r[3]==1 and r[4]=="f"] or [0])),max([r[5] for r in H if r[3]==1 and r[4]=="b"] or [0]),max([r[5] for r in H if r[3]!=1] or [0])))
print("CONTROLS best places:"); C=collections.defaultdict(list)
for r in R:
    if con(r[2]): C[r[2],r[4]].append(r)
for k,v in sorted(C.items()): v.sort(key=lambda r:-r[5]); print("   ",k,"; ".join("%.3f %s %s %.1f s"%(r[5],NM[r[0]][:22],r[1],r[6]) for r in v[:5]))
