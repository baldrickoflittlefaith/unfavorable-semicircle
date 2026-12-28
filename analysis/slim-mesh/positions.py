import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
import numpy as np
from collections import defaultdict
from scipy.spatial import cKDTree
from surface import quad
F=np.load(o+"/rgb.npy"); cl=np.load(o+"/cl.npy"); place=np.load(o+"/place2.npy"); V=np.load(o+"/verts.npy"); id={tuple(v.tolist()):i for i,v in enumerate(V)}
P=14130; cor=np.array([[id[q[0]],id[q[1]],id[q[3]]] for q in (quad(*p) for p in place)]).ravel()   # corner of every frame, counted from frame 2
C=np.full((6,len(V),3),np.nan); N=np.zeros((6,len(V)),int); U=C.copy()
for k in range(6):
    f=np.arange(P)+2+k*P; use=defaultdict(list); 
    for n,x in zip(f,cor): 
        if n<len(F): use[x].append(n)
    for x,ns in use.items():
        c=[n for n in ns if cl[n]==0]; N[k,x]=len(c)
        if c: C[k,x]=np.median(F[c],0)
        elif len(ns)>=3: U[k,x]=np.max(F[ns],0)
np.savez(o+"/colour.npz",C=C,N=N,U=U,V=V,cor=cor); print("corners with an undisturbed colour, by round",(N>0).sum(1),"with 2 or more",(N>1).sum(1))
def white(x): m=x.mean(0); w,v=np.linalg.eigh(np.cov((x-m).T)); return (x-m)@v/np.sqrt(w),(m,v,np.sqrt(w))
rng=np.random.default_rng(0)
def search(G,x,tries=300,mirror=False):
    "affine map of the grid places G onto the colours x"
    g,_=white(G.astype(float)); y,_=white(x); g=g*(np.array([-1,1,1]) if mirror else 1); T=cKDTree(y); best=[]
    for _ in range(tries):
        q,_r=np.linalg.qr(rng.normal(size=(3,3))); q*=np.sign(np.linalg.det(q)); M=q; s=np.zeros(3)
        for it in range(25):
            z=g@M+s; d,i=T.query(z); d2,j=cKDTree(z).query(y); A=np.r_[g,g[j]]; B=np.r_[y[i],y]; w=np.r_[d,d2]; k=w<np.quantile(w,.9); X=np.linalg.lstsq(np.c_[A[k],np.ones(k.sum())],B[k],rcond=None)[0]; M,s=X[:3],X[3]
        z=g@M+s; best.append((float(np.median(cKDTree(z).query(y)[0])+np.median(T.query(z)[0])),M,s))
    best.sort(key=lambda b:b[0]); return best
if __name__=="__main__":
    x=C[0][N[0]>1]; 
    for nm,G,m in (("grid shape",V,False),("grid shape mirrored",V,True),("plain cloud",rng.multivariate_normal(V.mean(0),np.cov(V.T),len(V)),False)):
        b=search(G,x,120,m); print(nm,"fit (whitened units) best",[round(q[0],3) for q in b[:6]],"median",round(b[len(b)//2][0],3),flush=True)
