"""Test 2b.  nice PYTHON -B analysis/slim-mesh/merge.py SCRATCH"""
import sys; sys.path.insert(0,"analysis/slim-mesh")
from common import *
out=sys.argv[1]; W=rounds(unwaved(joined())).astype("f4"); rng=np.random.default_rng(1); ed=np.r_[0,.5,1,1.5,2,3,4,5,6,8,10,12,14,16,18,20,22,24,26,30,35,40,50,300]; nb=len(ed)-1
def dens(d): h=np.histogram(d,ed)[0]+.5; return h/h.sum()
a,b=rng.integers(0,P,(2,1000000)); a,b=a[a!=b],b[a!=b]; f0=np.stack([dens(np.linalg.norm(W[k,a]-W[k,b],axis=1)) for k in range(6)])
sel=[[] for _ in range(6)]
for g in range(1,7):
    q=np.linalg.norm(W[:,g:]-W[:,:-g],axis=2)
    for k in range(6): sel[k]+=list(q[k][(np.delete(q,k,0)<2).sum(0)>=3])
f1=np.stack([dens(x) for x in sel]); f1=(f1+f1.mean(0))/2; L=np.log(f1/f0).astype("f4"); print("score per distance step, mean of rounds",dict(zip(ed[:-1],L.mean(0).round(1).tolist())))
def score(X,Y,rows):
    s=0
    for k in range(6): d=np.sqrt(np.maximum(((X[k,rows][:,None]-Y[k][None])**2).sum(2),0)); s=s+L[k][np.minimum(np.searchsorted(ed,d,side="right")-1,nb-1)]
    return s
H=np.arange(-60,41,1.); C=np.stack([np.roll(W[k],1000*k,0) for k in range(6)]); ht=np.zeros(len(H)-1,int); hc=ht.copy(); keep=[]
for i in range(0,P,300):
    r=np.arange(i,min(P,i+300)); s=score(W,W,r); s[r[:,None]>=np.arange(P)[None]]=-99; ht+=np.histogram(s,H)[0]; x,y=np.where(s>4); keep.append(np.c_[r[x],y,s[x,y]])
    s=score(C,C,r); s[r[:,None]>=np.arange(P)[None]]=-99; hc+=np.histogram(s,H)[0]
np.save(out+"/pairs.npy",np.concatenate(keep)); 
for z in range(0,24): j=int(np.where(H==z)[0][0]); print("score >",z,"true",ht[j:].sum(),"misaligned",hc[j:].sum())
