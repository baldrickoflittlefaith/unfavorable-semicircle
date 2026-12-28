"""Average-link groups from pair scores (all pairs in neighbourhoods), prints some."""
import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
X=rounds(unwaved(np.load(o+"/rgb.npy")))
ed=np.r_[0,.5,1,1.5,2,3,4,5,6,8,10,12,14,16,18,20,22,24,26,30,35,40,50,300]
rng=np.random.default_rng(1); a,b=rng.integers(0,P,(2,1000000)); den=lambda d:(lambda h:h/h.sum())(np.histogram(d,ed)[0]+.5)
f0=np.stack([den(np.linalg.norm(X[k,a]-X[k,b],axis=1)) for k in range(6)])
p=np.load(o+"/pairs.npy"); a,b=p[:,0].astype(int),p[:,1].astype(int); q=np.linalg.norm(X[:,a]-X[:,b],axis=2); far=b-a>12
f1=np.stack([den(q[k][((np.delete(q,k,0)<4).sum(0)>=3)&far]) for k in range(6)]); f1=(f1+f1.mean(0))/2; L=np.log(f1/f0); np.savez(o+"/score.npz",ed=ed,L=L); print("score by distance",dict(zip(ed.tolist(),L.mean(0).round(1).tolist())))
def sc(A,B):
    s=0
    for k in range(6): d=np.linalg.norm(X[k,A][:,None]-X[k,B][None],axis=2); s=s+L[k][np.clip(np.searchsorted(ed,d,side="right")-1,0,len(ed)-2)]
    return s
# greedy: seeds by degree; group grows by mean score to members
SS=np.concatenate([sc(np.arange(i,min(P,i+400)),np.arange(P)).astype("f2") for i in range(0,P,400)]); np.fill_diagonal(SS,0); np.save(o+"/S.npy",SS)
import heapq
lab=np.arange(P); mem={i:[i] for i in range(P)}; sumS={}
I,J=np.where(np.triu(SS>6,1)); h=[(-float(SS[i,j]),int(i),int(j),1,1) for i,j in zip(I,J)]; heapq.heapify(h); 
while h:
    s,i,j,ni,nj=heapq.heappop(h)
    if i not in mem or j not in mem or len(mem[i])!=ni or len(mem[j])!=nj: continue
    mem[i]+=mem.pop(j); m=mem[i]; r=SS[m].astype("f4").mean(0); c=set(lab[np.where(r>3)[0]].tolist())
    for x in m: lab[x]=i
    for y in set(lab[list(np.where(r>3)[0])].tolist()):
        if y==i or y not in mem: continue
        v=float(SS[np.ix_(m,mem[y])].astype("f4").mean())
        if v>6: heapq.heappush(h,(-v,i,y,len(m),len(mem[y]))) 
np.save(o+"/lab.npy",lab); s=np.bincount(lab); s=s[s>0]; print("groups",len(s),"sizes",np.bincount(np.minimum(s,40)).tolist())
big=sorted(mem,key=lambda k:-len(mem[k]))
for g in big[3:60:14]:
    m=np.array(sorted(mem[g])); print("group of",len(m)); 
    for x in m: print(f"  {x:6d} {'BCA'[x%3]}"," | ".join("%4d%4d%4d"%tuple(X[k,x].round()) for k in range(6)))
