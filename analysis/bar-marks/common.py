"""Shared steps: reading the marks, sorting them, measuring the link.   WORK holds NAME.y.npy from analysis/sn-bars/extract.py"""
import numpy as np
from scipy.cluster.vq import kmeans2
K,G=35,12
def strip(y): return np.asarray(y[:,37:50,:30],np.float32)/64
def full(s):
    "sets with one full line of ten cells, as in round 15"
    on=s[:,2:4]>60; w=np.where(on.any((1,2)),30-np.argmax(on.any(1)[:,::-1],1),0); return np.flatnonzero((w>=18)&(w<=20)&~(s[:,5:7]>60).any((1,2)))
def cells(s): f=s[:,2:4,:20]; return np.stack([f[:,0,0::2],f[:,0,1::2],f[:,1,0::2],f[:,1,1::2]],-1)
def near(c,cen): return np.stack([((c[k:k+4000,:,None]-cen)**2).sum(-1).argmin(-1) for k in range(0,len(c),4000)]) if 0 else np.concatenate([((c[k:k+4000,:,None]-cen)**2).sum(-1).argmin(-1) for k in range(0,len(c),4000)])
def groups(c,k,start=None,seed=0):
    r=np.random.default_rng(seed); t=c[:,1:9].reshape(-1,c.shape[-1]); t=t[r.permutation(len(t))[:30000]]
    if start is not None: return kmeans2(t,start.copy(),minit="matrix",iter=40)[0]
    return min((kmeans2(t,k,minit="++",seed=z,iter=40) for z in range(8)),key=lambda q:((t-q[0][q[1]])**2).sum())[0]
def coarse(y):
    "root mean square error of the bars: rows 0 to 37, columns 0 to 19, against their two levels"
    b=np.asarray(y[:,:38,:20],np.float32)/64; t=np.where(b>125.5,235.,16.); return np.sqrt(((b-t)**2).mean((1,2)))
def phi(x,z,k):
    "1000 (chi squared - degrees of freedom) / lines"
    h=np.bincount(x*k+z,minlength=k*k).reshape(k,k).astype(float); a,b=h.sum(1),h.sum(0); n=h.sum(); e=np.outer(a,b)/n; m=e>0; return 1000*(((h-e)[m]**2/e[m]).sum()-((a>0).sum()-1)*((b>0).sum()-1))/n
def link(a,k,ds=(1,2,3,4,5,6,7)): return np.array([np.mean([phi(a[:,p],a[:,p+g],k) for p in range(1,9-g)]) for g in ds])
def spread(a,k,ds=(1,2,3,4,5,6,7),far=False,shuf=12,seed=0):
    "error of L when nothing is linked: cells shuffled between lines, the spread of L over the shuffles"
    r=np.random.default_rng(seed); v=np.array([link(np.stack([r.permutation(a[:,p]) for p in range(10)],1),k,ds) for _ in range(shuf)]); return v.mean(1).std(ddof=1) if far else v.std(0,ddof=1)
def later(a,k,gap,idx):
    "same cell of two full lines whose sets are gap apart"
    pos=np.full(idx.max()+gap+2,-1); pos[idx]=np.arange(len(idx)); q=pos[idx+gap]; m=q>=0; return np.mean([phi(a[m,p],a[q[m],p],k) for p in range(1,9)]),int(m.sum())

# ---- the seven shapes of step 0d ----
def shapes(c,T,S0=None,turns=6):
    "sort cells into the shapes T; the effect of the mark before is fitted and taken off; returns numbers, shapes, effect"
    m=len(T); r=T.copy(); S=np.zeros((m,4)) if S0 is None else S0.copy()
    for turn in range(turns):
        y=c.copy()
        if turn or S0 is not None: y[:,1:]-=S[lab[:,:9]] if turn else S[near(c,r)[:,:9]]
        lab=near(y,r)
        prev=lab[:,0:8].ravel(); own=lab[:,1:9].ravel(); x=c[:,1:9].reshape(-1,4)
        for _ in range(6):
            r=np.stack([(x-S[prev])[own==u].mean(0) if (own==u).sum()>50 else r[u] for u in range(m)]); S=np.stack([(x-r[own])[prev==u].mean(0) if (prev==u).sum()>50 else S[u] for u in range(m)]); S-=S.mean(0)
    y=c.copy(); y[:,1:]-=S[lab[:,:9]]; return near(y,r),r,S
def pieces(a,k,n=5,r=None):
    "pairs of lines with the same n marks in the same columns, over what lines cut and joined at equal marks give"
    r=np.random.default_rng(0) if r is None else r; w=k**np.arange(n)
    def count(b): return sum((lambda q:(q*(q-1)/2).sum())(np.bincount(b[:,p:p+n]@w).astype(float)) for p in range(1,10-n))
    def swap(b):
        b=b.copy()
        for p in range(1,9):
            for v in range(k): i=np.flatnonzero(b[:,p]==v); b[i,p+1:]=b[r.permutation(i),p+1:]
        return b
    sw=[swap(a) for _ in range(6)]; return count(a)/np.mean([count(b) for b in sw]),np.mean([link(b,k) for b in sw],0)
def coarse2(y):
    z=np.asarray(y[:,:37,:20],np.float32)/64; t=z>125.5; hi,lo=z[t].mean(),z[~t].mean(); return np.sqrt(((z-np.where(t,hi,lo))**2).mean((1,2)))
def wide20(s):
    i=full(s); f=s[i]; w=30-np.argmax((f[:,2:4]>60).any(1)[:,::-1],1); return i[w==20]
def read(y,T7,S7):
    "all measures of one series or own video, lines 20 wide"
    s=strip(y); i=wide20(s); a,_,_=shapes(cells(s[i]),T7,S7); b=a[:,1:9]; e=coarse2(y[i]); L=link(a,7); pr,ch=pieces(a,7); lt,nl=later(a,7,20,i); q=np.argsort(e); n=len(q)//4
    return dict(lines=len(i),bars=float(np.median(e)),L=L,far=float(L[1:5].mean()),err=float(spread(a,7,(2,3,4,5),far=True)),chain=float(ch[1:5].mean()),pieces=float(pr),later=float(lt),fine=float(link(a[q[:n]],7,(2,3,4,5)).mean()),rough=float(link(a[q[-n:]],7,(2,3,4,5)).mean()),qerr=float(spread(a[q[:n]],7,(2,3,4,5),far=True)),
      inside=float(np.mean([phi(a[:,p],a[:,p+1],7) for p in(2,4,6)])),across=float(np.mean([phi(a[:,p],a[:,p+1],7) for p in(1,3,5,7)])),half=[float(x) for x in rowlink(s[i])])
def rowlink(f):
    "rows 39 and 40 apart: right pixel of each mark in 6 groups, L at 2 to 5 apart, not inside one block"
    out=[]
    for r in(2,3): v=f[:,r,1:20:2]; e=np.quantile(v[:,1:9],np.arange(1,6)/6); out.append(link(np.digitize(v,e),6,(2,3,4,5)).mean())
    return out
def grid(a): return [phi(a[:,p],a[:,z],7) for p in range(1,8) for z in range(p+1,9)]
_read=read
def read(y,T7,S7):
    d=_read(y,T7,S7); s=strip(y); a,_,_=shapes(cells(s[wide20(s)]),T7,S7); d["grid"]=[float(x) for x in grid(a)]; return d
