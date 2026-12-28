"""Test 24b."""
import sys; o=sys.argv[1]
import numpy as np
from scipy.spatial import cKDTree
F=np.load(o+"/steady.npy"); cl=np.load(o+"/cl.npy"); z=np.load(o+"/colour.npz"); cor,V=z["cor"],z["V"]; P=14130; nv=len(V); g=np.argsort(cor,kind="stable"); st=np.searchsorted(cor[g],np.arange(nv+1)); rng=np.random.default_rng(0); U=[[ [n for n in g[st[v]:st[v+1]]+2+k*P if n<len(F) and cl[n]==0] for v in range(nv)] for k in range(6)]
med=lambda n:np.median(F[n],0)
A=[];B=[];H=[]   # A: from the first two or more uses; B: every corner, from the uses not in A where A exists, else all; H: which corners B holds
for k in range(6):
    a=np.full((nv,3),np.nan);b=a.copy()
    for v,u in enumerate(U[k]):
        if len(u)>=3: h=max(2,len(u)//2); a[v]=med(u[:h]); b[v]=med(u[h:])
        elif u: b[v]=med(u)
    A.append(a);B.append(b)
cov=[(~np.isnan(b[:,0])).mean() for b in B]; print("corners with an estimate B, by round",np.round(cov,2)); T=[cKDTree(b[~np.isnan(b[:,0])]) for b in B]; I=[np.where(~np.isnan(b[:,0]))[0] for b in B]
print("outer points = at most m others of the round within 7 levels. Shares with a partner within 2.5 levels")
for m in (1,3,6):
    R=[]
    for i in range(6):
        k=np.where(~np.isnan(A[i][:,0]))[0]; nb=np.array([sum(I[i][x]!=v) for v,x in zip(k,T[i].query_ball_point(A[i][k],7))]).reshape(-1).astype(int) if 0 else np.array([len([1 for q in x if I[i][q]!=v]) for v,x in zip(k,T[i].query_ball_point(A[i][k],7))]); k=k[nb<=m]; a=A[i][k]
        same=np.linalg.norm(a-B[i][k],axis=1); d2,i2=T[i].query(a,k=2); own=np.where(I[i][i2[:,0]]==k,d2[:,1],d2[:,0]); keep=rng.random(len(k))<np.mean(cov); ctl=np.where(keep,np.minimum(same,own),own); f=lambda d:round(float((d<2.5).mean()),2)
        R.append((len(k),f(ctl),f(own),[f(T[j].query(a)[0]) if j!=i else None for j in range(6)]))
    print("m =",m); [print("  round",i+1,r[0],"points | if one list were dealt out anew (control)",r[1],"| nearest other corner of the round",r[2],"| in rounds 1 to 6",r[3]) for i,r in enumerate(R)]
    n=np.array([r[0] for r in R[:5]]); print("  rounds 1-5 together: control",round(float(sum(r[0]*r[1] for r in R[:5])/n.sum()),3),"own",round(float(sum(r[0]*r[2] for r in R[:5])/n.sum()),3),"other rounds",round(float(sum(r[0]*np.mean([x for j,x in enumerate(r[3]) if x is not None and j<5]) for r in R[:5])/n.sum()),3),"points",n.sum())
