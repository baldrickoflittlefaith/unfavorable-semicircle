"""1s: 101 files, one of them silence.  Use: python3 -B depth_101.py CIRCLE.npy LABELS.npz OUTFOLDER > depth_101.txt"""
import sys,csv; import numpy as np; Q=101
q=np.load(sys.argv[1]).astype(int); at,v=q[:100],q[100:]; num=[int(r["depth_number"]) for r in csv.DictReader(open("analysis/depth/clips.tsv"),delimiter="\t") if r["file"]=="long"]; held=np.zeros(len(v),bool); held[num]=True; print("saved clips",held.sum(),"with a piece",int((v>=0).sum()),"silent",int((held&(v<0)).sum()))
def tri(v,i=55,j=34): t=np.arange(max(i,j),len(v)); t=t[(v[t]>=0)&(v[t-i]>=0)&(v[t-j]>=0)]; return v[t],v[t-i],v[t-j]
def bad(p,T,k=None):
    d=(p[T[0]]-p[T[1]]+p[T[2]])%Q
    if k is None: c=np.bincount(d,minlength=Q); s=c+np.roll(c,1); k=int(s.argmax())
    return int(((d!=k)&(d!=(k-1)%Q)).sum()),k
T=tri(v); o=list(np.argsort(at)); r=[]
for e in range(100): x=o[:e]+[100]+o[e:]; p=np.argsort(x); r.append((*bad(p,T),e))
r.sort(); print("triples broken with the free place at the best three positions:",[(a,"after piece",int(o[e-1])+1) for a,k,e in r[:3]],"of",len(T[0])); b,k,e=r[0]; p=(np.argsort(o[:e]+[100]+o[e:])-k)%Q
w=np.where(held&(v<0),100,v); S=[a for a in np.array(tri(w)).T if (a==100).any()]; S=tuple(np.array(S).T); d=(p[S[0]]-p[S[1]]+p[S[2]])%Q
print("silent clips as the free file: triples",len(S[0]),"broken",bad(p,S,0)[0],"; clips by themselves:",end=" "); one=S[0][(S[0]==100).astype(int)+(S[1]==100)+(S[2]==100)==1]
g=np.random.default_rng(0); f=p.copy(); res=[]
for x in range(Q): d=0; P=lambda a: np.where(a==100,x,p[a]); y=(P(S[0])-P(S[1])+P(S[2]))%Q; res.append((int(((y!=0)&(y!=Q-1)).sum()),x))
print("other numbers for silence, fewest broken:",sorted(res)[:3]); q0=np.argsort(p); print("files 0 to 100 (0 = silence):",[0 if a==100 else int(a)+1 for a in q0])
K=[[36,45,51,52,95,26,71,48,6,1],[18,82,30,97,13,68],[76,54,39,34],[56,64,38,60,50],[11,47]]; print("steps between the 22 known neighbours:",[[int(p[y-1]-p[x-1]) for x,y in zip(r,r[1:])] for r in K])
W=tri(w); print("all clips: triples",len(W[0]),"broken",bad(p,W,0)[0],"; distances 54, 34:",bad(p,tri(w,54,34),0)[0],"of",len(tri(w,54,34)[0]))
F=np.where(w>=0,p[np.maximum(w,0)],-1); open(sys.argv[3]+"/files101.txt","w").write(" ".join(map(str,F))); np.save(sys.argv[3]+"/p101.npy",p)
