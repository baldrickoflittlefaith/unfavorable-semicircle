"""Tests 1 and 2 of CHECKS.txt.  nice PYTHON -B analysis/slim-mesh/explore1.py   (project folder)"""
import numpy as np
from scipy.spatial import cKDTree
P=14130; S=np.concatenate([np.fromfile(f"viewer/composites/series/slim-{i}.rgb",np.uint8).reshape(-1,3)[:21600] for i in range(4)]).astype(float)
t=np.arange(len(S)); B=np.c_[np.ones(len(S)),np.cos(2*np.pi*t/342.5),np.sin(2*np.pi*t/342.5)]
c=np.linalg.lstsq(B,S,rcond=None)[0]; print("wave size r g b",np.hypot(c[1],c[2]).round(2),"phase",np.degrees(np.arctan2(c[2],c[1])).round(0))
W=S-B[:,1:]@c[1:]
R=np.stack([S[k*P:(k+1)*P] for k in range(6)]); Rw=np.stack([W[k*P:(k+1)*P] for k in range(6)])
print("TEST 1")
for name,X in (("raw",R),("wave off",Rw)):
    d=[]; 
    for g in range(1,7):
        q=np.linalg.norm(X[:,g:]-X[:,:-g],axis=2)
        for k in range(6):
            o=np.delete(q,k,0); s=(o<2.01).sum(0)>=3; d+=list(q[k][s])
    d=np.array(d); print(name,len(d),"held-out distances; quantiles 10 25 50 75 90 95:",np.quantile(d,[.1,.25,.5,.75,.9,.95]).round(1),"within 3:",(d<3).mean().round(3))
g_all=[]
for g in range(1,41):
    q=np.linalg.norm(Rw[:,g:]-Rw[:,:-g],axis=2); n=(q<2.5).sum(0); g_all.append(n)
n=np.concatenate(g_all); print("pairs 1-40 apart, number of rounds within 2.5:",np.bincount(n,minlength=7))
print("TEST 2")
def pairs(X,T):
    Y=X.transpose(1,0,2).reshape(X.shape[1],-1); t=cKDTree(Y); r=t.query_pairs(T*np.sqrt(1.0)*2.2,output_type="ndarray"); m=np.linalg.norm(X[:,r[:,0]]-X[:,r[:,1]],axis=2).max(0); return r,m
C=np.stack([np.roll(Rw[k],1000*k,0) for k in range(6)])
r,m=pairs(Rw,8); rc,mc=pairs(C,8)
for T in (1.5,2,2.5,3,3.5,4,5,6,8): print(f"  largest round distance < {T}: true {(m<T).sum()}, misaligned {(mc<T).sum()}")
