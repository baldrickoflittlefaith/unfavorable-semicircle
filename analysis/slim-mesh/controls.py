"""Test 30."""
import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
import numpy as np
from scipy.spatial import cKDTree
F=np.load(o+"/rgb.npy"); cl=np.load(o+"/cl.npy"); z=np.load(o+"/colour.npz"); C,N,V,cor=z["C"],z["N"],z["V"].astype(float),z["cor"]; P=14130; rng=np.random.default_rng(0)
g=np.argsort(cor,kind="stable"); st=np.searchsorted(cor[g],np.arange(len(V)+1)); D=[];E=[]
for k in range(5):
    for v in range(len(V)):
        u=g[st[v]:st[v+1]]; u=u[cl[u+2+k*P]==0]
        for i in range(len(u)):
            for j in range(i): D.append((abs(u[i]-u[j]),np.linalg.norm(F[u[i]+2+k*P]-F[u[j]+2+k*P])))
D=np.array(D); print("(a) two undisturbed uses of a corner in one round, median distance by gap in frames:"); 
for a,b in ((1,4),(4,10),(10,50),(50,200),(200,1000),(1000,4000),(4000,14130)): m=(D[:,0]>=a)&(D[:,0]<b); print("   ",a,b,m.sum(),np.median(D[m,1]).round(2),"90%",np.quantile(D[m,1],.9).round(1))
print("(b) one round, each corner estimated from two different frames: outer points (<=4 within 6): nearest estimate of the other set, and of the own set")
for k in range(5):
    A=np.full((len(V),3),np.nan);B=A.copy()
    for v in range(len(V)):
        u=g[st[v]:st[v+1]]; u=u[cl[u+2+k*P]==0]
        if len(u)>1: A[v]=F[u[0]+2+k*P]
        if len(u): B[v]=F[u[-1]+2+k*P]
    a=np.where(~np.isnan(A[:,0]))[0]; b=np.where(~np.isnan(B[:,0])&(rng.random(len(V))<.98))[0]; b=b[(rng.random(len(b))<.63)|~np.isin(b,a)]; own=C[k][N[k]>0]; out=np.array([len(x)-1 for x in cKDTree(own).query_ball_point(A[a],6)])<=4; d=cKDTree(B[b]).query(A[a[out]])[0]; print("   round",k+1,out.sum(),"median",np.median(d).round(2),"within 3:",(d<3).mean().round(2))
import shape_search as SS
G=SS.white(V)*[8.1,17.2,27.4]; q=np.linalg.qr(rng.normal(size=(3,3)))[0]; x=(G@q)[rng.random(len(V))<.63]; x=x+rng.normal(0,2,x.shape); a,b=SS.best(SS.dens(SS.white(x)),SS.white(V)); print("(c) planted: the grid shape itself as colours, 63%, blur 2 levels: found at",[round(t[0],3) for t in b[:5]])
a,b=SS.best(SS.dens(SS.white(x)),SS.white(V)*[-1,1,1]); print("    its mirror image against it:",[round(t[0],3) for t in b[:5]])
