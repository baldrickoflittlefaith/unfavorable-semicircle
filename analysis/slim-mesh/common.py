"""Shared by the programs of this folder: SLIM's rounds with the slow wave taken off."""
import numpy as np
P=14130
def joined(): return np.concatenate([np.fromfile(f"viewer/composites/series/slim-{i}.rgb",np.uint8).reshape(-1,3)[:21600] for i in range(4)]).astype(float)
def unwaved(S):
    t=np.arange(len(S)); B=np.c_[np.ones(len(S)),np.cos(2*np.pi*t/342.5),np.sin(2*np.pi*t/342.5)]; c=np.linalg.lstsq(B,S,rcond=None)[0]; return S-B[:,1:]@c[1:]
def rounds(X,n=6): return np.stack([X[k*P:(k+1)*P] for k in range(n)])
def turn(A,B,w=None):
    "rotation and shift taking A onto B: returns f"
    ma,mb=A.mean(0),B.mean(0); u,_,v=np.linalg.svd((A-ma).T@(B-mb)); s=np.diag([1,1,np.sign(np.linalg.det(u@v))]); M=u@s@v; return lambda x:(x-ma)@M+mb
