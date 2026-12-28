"""Finds the shapes of the marks without knowing their number; widths; effect on the next mark."""
import numpy as np
from scipy.cluster.vq import kmeans2
def strip(y): return np.asarray(y[:,37:50,:30],np.float32)/64
def full(s):
    on=s[:,2:4]>60; w=np.where(on.any((1,2)),30-np.argmax(on.any(1)[:,::-1],1),0); return np.flatnonzero((w>=19)&(w<=21)&~(s[:,5:7]>60).any((1,2)))
def cells(s): f=s[:,2:4,:20]; return np.stack([f[:,0,0::2],f[:,0,1::2],f[:,1,0::2],f[:,1,1::2]],-1)
def near(c,r): return ((c[...,None,:]-r)**2).sum(-1).argmin(-1)
def joined(v,r,gap):
    "nearest groups joined until all are gap apart"
    lab=near(v,r); n=np.bincount(lab,minlength=len(r)).astype(float); r=np.stack([v[lab==u].mean(0) if n[u] else r[u] for u in range(len(r))]); r,n=r[n>0],n[n>0]
    while len(r)>1:
        d=((r[:,None]-r)**2).sum(-1)+1e9*np.eye(len(r)); a,b=np.unravel_index(d.argmin(),d.shape)
        if d[a,b]>=gap*gap: break
        r[a]=(n[a]*r[a]+n[b]*r[b])/(n[a]+n[b]); n[a]+=n[b]; r,n=np.delete(r,b,0),np.delete(n,b)
    return r,n/n.sum()
def shapes(c,k=30,gap=20.,least=.02,turns=8,seed=0):
    "c lines x 10 x 4 -> shapes, shares, effect of the mark before, numbers"
    y=c.copy(); rng=np.random.default_rng(seed)
    for t in range(turns):
        v=y[:,1:9].reshape(-1,4); q=v[rng.permutation(len(v))[:12000]]
        r=min((kmeans2(q,k,minit="++",seed=z,iter=25) for z in range(3)),key=lambda z:((q-z[0][z[1]])**2).sum())[0]; r=r[np.isfinite(r).all(1)]
        r,_=joined(v,r,gap)
        for _ in range(5): lab=near(v,r); n=np.bincount(lab,minlength=len(r)); r=np.stack([v[lab==u].mean(0) for u in range(len(r)) if n[u]>0])
        r,n=joined(v,r,gap); r=r[n>=least]; lab=near(y,r); own,pv=lab[:,1:9].ravel(),lab[:,0:8].ravel(); x=c[:,1:9].reshape(-1,4); S=np.zeros_like(r)
        for _ in range(8):
            r=np.stack([(x-S[pv])[own==u].mean(0) for u in range(len(r))]); S=np.stack([(x-r[own])[pv==u].mean(0) for u in range(len(r))]); S-=S.mean(0)
        y=c.copy(); y[:,1:]-=S[lab[:,:9]]
    lab=near(y,r); n=np.bincount(lab[:,1:9].ravel(),minlength=len(r))/lab[:,1:9].size; return r,n,S,lab
def widths(s,lab,k):
    "width of each shape in pixels, relative to their mean, from the light at the end of the line"
    light=((s[:,2:4,18:23]-16)/216).sum(2).mean(1); C=np.stack([(lab[:,:9]==u).sum(1) for u in range(k)],1).astype(float); D=np.eye(k)[lab[:,9]]; X=np.c_[D,C[:,1:]-C[:,:1]*0]; b=np.linalg.lstsq(np.c_[D,C[:,:-1]],light,rcond=None)[0]; w=np.r_[b[k:],0]; edge=((s[:,2:4,18]-16)/216).mean(); return (w-w.mean())/edge
def read(y):
    s=strip(y); i=full(s); f=s[i]; c=cells(f); r,n,S,lab=shapes(c); w=widths(f,lab,len(r)); return dict(R=r,share=n,E=S[:,[0,2]].mean(1),width=w,lines=len(i),lab=lab,idx=i,c=c)
