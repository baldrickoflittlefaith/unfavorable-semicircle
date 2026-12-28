"""From many probable layouts, one: the layout with the greatest expected number of right pairs. For every pair of videos (i, i-d) the share of the layouts that put them one above the other within a column is counted;
a best path then places all videos so that the sum of these shares over its pairs is greatest."""
import numpy as np,numba as nb
@nb.njit
def shares(S,W,tol):
    m,n=S.shape; A=np.zeros((n,W+tol+1),np.float32)
    for s in range(m):
        a=0
        for i in range(n):
            while S[s,i]-S[s,a]>W+tol: a+=1
            b=a
            while b<i and S[s,i]-S[s,b]>=W-tol:
                if i-b<=W+tol: A[i,i-b]+=1.
                b+=1
    return A/m
@nb.njit
def path(A,lo,hi,W,KM,lam,em):
    """positions by dynamic programming over the number of empty places so far; each survivor carries the last row it made"""
    n=len(A); G=int((hi-lo).max())+1; H=np.full((G,W),-1,np.int32); c=np.full(G,-1e18); c[:]=-1e18; c[0]=0.; bk=np.zeros((n,G),np.uint8); base=lo[0]
    for i in range(n):
        sh=lo[i]-(lo[i-1] if i else lo[0]); nc=np.full(G,-1e18); 
        # state s means lo[i]+s empty places before video i; states move by sh when the window moves
        for s in range(min(G,hi[i]-lo[i]+1)-1,-1,-1):
            b=-1e18; kb=0
            for k in range(KM+1):
                u=s+sh-k
                if i==0: 
                    if k==0 and s==0: b=0.
                    continue
                if u<0 or u>=G: continue
                if c[u]>b: b=c[u]; kb=k
            nc[s]=b; bk[i,s]=kb
        if sh==0 or i==0: 
            for s in range(G-1,-1,-1):
                if nc[s]>-1e17:
                    if bk[i,s]: H[s]=H[s-bk[i,s]]
        else:
            H2=np.full((G,W),-1,np.int32)
            for s in range(G):
                if nc[s]>-1e17: H2[s]=H[s+sh-bk[i,s]]
            H=H2
        for s in range(G):
            if nc[s]<-1e17: continue
            p=i+lo[i]+s
            for k in range(1,bk[i,s]+1): H[s,(p-k)%W]=-1
            a=H[s,p%W]
            if a>=0 and i-a<A.shape[1]: nc[s]+=A[i,i-a]-lam
            elif a<0 and p>=W: nc[s]+=em[i]
            H[s,p%W]=i
        c=nc
    s=int(np.argmax(c)); o=np.zeros(n,np.int64); best=c[s]
    for i in range(n-1,-1,-1):
        o[i]=i+lo[i]+s
        if i: s=s+(lo[i]-lo[i-1])-bk[i,s]
    return o,best
def consensus(S,W,tol=1,lam=0.,room=15,KM=40,rule=3):
    S=np.asarray(S,np.int64); S=S-S[:,:1]; n=S.shape[1]; A=shares(S,W,tol); g=S-np.arange(n); lo=np.maximum.accumulate(np.maximum(g.min(0)-room,0)); lo=np.minimum.accumulate(lo[::-1])[::-1]; hi=g.max(0)+room; lo[0]=0
    for i in range(n-2,-1,-1): lo[i]=max(lo[i],0) if i==0 else max(lo[i],lo[i+1]-KM//2) if lo[i+1]-lo[i]>KM//2 else lo[i]
    hi=np.maximum(hi,lo+1); lo[0]=0; assert (np.diff(lo)<=KM//2)[1:].all(); lo,hi=lo.astype(np.int64),np.maximum(hi,lo+1).astype(np.int64); em=empties(S,W)
    def run(e): p,b=path(A,lo,hi,W,KM,lam,e.astype(np.float32)); assert b>-1e17; return p-p[0]
    if rule<3: return run(em if rule==2 else 0*em),A
    want=em.sum(); u,v=0.,1.; p=run(em)          # third rule: as many videos under an empty place as the drawn layouts have
    for _ in range(7):
        m=(u+v)/2; p=run(em+m); at=np.zeros(p[-1]+1,bool); at[p]=1; have=(~at[p[p>=W]-W]).sum()
        if abs(have-want)<=.03*want: break
        u,v=(m,v) if have<want else (u,m)
    return p,A
@nb.njit
def empties(S,W):
    """share of the layouts in which the place straight above video i is empty"""
    m,n=S.shape; e=np.zeros(n,np.float32)
    for s in range(m):
        at=np.zeros(S[s,n-1]+1,np.uint8)
        for i in range(n): at[S[s,i]]=1
        for i in range(n):
            if S[s,i]>=W and at[S[s,i]-W]==0: e[i]+=1.
    return e/m
def certainty(p,A,W):
    """expected truth of each pair the layout claims: nan where the place above is empty"""
    at=np.full(p.max()+1,-1); at[p]=np.arange(len(p)); a=np.where(p>=W,at[np.clip(p-W,0,None)],-1); i=np.arange(len(p)); d=i-a; ok=(a>=0)&(d<A.shape[1]); r=np.full(len(p),np.nan); r[a>=0]=0; r[ok]=A[i[ok],d[ok]]; return r
