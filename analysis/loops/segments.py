"""Joins neighbouring pieces with one delay into stretches (step 1), and checks HARVEST against analysis/harvest-map/map.tsv.  LOOPS=workfolder python -B segments.py > segments.txt     Marks as in table.py; ranges A and C; delays of 2 s or more; stretches of 3 pieces or more, longest first, at most 14 a channel."""
import os,numpy as np; W=os.environ["LOOPS"]+"/"; H=os.path.dirname(os.path.abspath(__file__))
def runs(z,q,dur):
    R=z[q]
    if not len(R): return []
    b=np.abs(R[R[:,4]==1][:,2]); m=max(.15,1.5*b.max() if len(b) else 0); m=max(.9,b.max()+.1) if m>.9 else m; P=41. if q[-1]=="C" else 8.192; hop=P/2 if dur<600 else P; tol=.012 if q[-1]=="C" else .0025; a=R[(R[:,4]==0)&(np.abs(R[:,2])>=m)&(R[:,1]>=2)]; out=[]
    for r in a[np.argsort(a[:,0])]:
        for o in out:
            if abs(o[1]-r[1])<=tol and 0<r[0]-o[3]<=hop*3.1: o[3]=r[0]; o[4].append(abs(r[2])); o[5].append(r[3]); break
        else: out.append([q,r[1],r[0],r[0],[abs(r[2])],[r[3]]])
    return [(q,o[1],o[2],o[3]+P,len(o[4]),float(np.median(o[4])),float(np.median(o[5]))) for o in out if len(o[4])>=3]
t=lambda s:"%d:%02d:%04.1f"%(s//3600,s%3600//60,s%60)
if __name__=="__main__":
    for l in open(W+"list.tsv"):
        r=l.rstrip("\n").split("\t"); z=np.load(W+"r/%s.npz"%r[0]); D=float(r[1]); first=True
        for q in z.files:
            if q[0] in "RD" or q[-1]=="B": continue
            S=sorted(runs(z,q,D),key=lambda o:o[2]-o[3])
            if not S: continue
            if first: print("\n%s  %s  %s"%(r[0],r[4].split("/")[-1][:40],t(D))); first=False
            print(" ",q,"; %d stretches"%len(S)," | ".join("%s to %s again %.3f s later (%.2f, second %.2f)"%(t(o[2]),t(o[3]),o[1],o[5],o[6]) for o in S[:14]))
    z=np.load(W+"r/f37feab9.npz"); S=[o for q in ("MA","MB","MC") for o in runs(z,q,35000)]; ok=n=0; R=np.concatenate([z[q] for q in ("MA","MB","MC")]); R=R[R[:,4]==0]; miss=[]
    for l in open(H+"/../harvest-map/map.tsv"):
        if l.startswith("start"): continue
        v=[float(x) for x in l.split("\t")[:6]]
        if v[5]<20: continue
        n+=1; k=(np.abs(R[:,1]-v[4])<.02)&(R[:,0]>=v[0]-9)&(R[:,0]<=v[1])&(np.abs(R[:,2])>=.15); ok+=bool(k.sum()>=2); 
        if k.sum()<2: miss.append((round(v[0]),round(v[4],2),round(v[5])))
    print("\nCONTROL HARVEST: of %d known replays of 20 s or more, %d come back at their known distance (each piece keeps only its six best and three nearest); not kept: %s"%(n,ok,miss[:12]))
