"""One cube, halved: centre and side fitted to the order. Prints score, ratio to the shape's longest side, and how far down the order goes."""
import sys; sys.path.insert(0,"analysis/point-order")
from orders import *
def key(Q,c,s,fl,o,lev): return morton(orient((Q-(c-s/2))/s,fl,o),lev)
def fit(Q,fl,o,I,seed,lev=8,n=450,c0=None,s0=None):
    r=np.random.default_rng(seed); lo,hi=np.percentile(Q,[.02,99.98],0); best=(9,)
    for ratio in ((1.,1.1,1.2) if s0 is None else (1,)):
        c=(lo+hi)/2 if c0 is None else c0; s=(hi-lo).max()*ratio if s0 is None else s0; b=bad(key(Q,c,s,fl,o,lev),I)
        for t in range(n):
            w=8*.995**t+.02; c2=c+r.normal(0,w,3)*(r.random(3)<.5); s2=s+r.normal(0,w)*(r.random()<.5); v=bad(key(Q,c2,s2,fl,o,lev),I)
            if v<b: b,c,s=v,c2,s2
        if b<best[0]: best=(b,c,s,lo,hi)
    return best
def frame(n):
    if not n.startswith("locus"): return np.eye(3)
    G=np.load("analysis/locus-grid/work/G.npy"); G=G/np.linalg.norm(G,axis=1)[:,None]; u,_,v=np.linalg.svd(G); return u@v
WAY={"dual":((1,1,-1),(0,1,2)),"fend-rest":((1,1,1),(0,1,2)),"locus-piece":((1,1,-1),(0,2,1))}
if __name__=="__main__":
    for n in sys.argv[1:]:
        Q=load(n)@frame(n).T; res=[]
        # all 48 ways again with the plain cube, then tune the best
        P=Q[::max(1,len(Q)//60000)]; I=pairs(len(P)); f=fit(P,*WAY[n],I,0); R=sorted((bad(key(P,f[1],f[2],fl,o,8),I),nm(fl,o)) for fl,o in W48); print("\n"+n,len(Q),"points. In this cube, best ways:",[(round(a,4),b) for a,b in R[:4]])
        for half in (0,1):
            for seed in (0,1,2):
                P=Q[half::2]; P=P[::max(1,len(P)//60000)]; I=pairs(len(P)); b,c,s,lo,hi=fit(P,*WAY[n],I,seed); res.append((b,*c,s,s/(hi-lo).max())); print("   half %d seed %d: score %.4f centre %s side %.2f ratio %.4f"%(half,seed,b,c.round(2).tolist(),s,s/(hi-lo).max()),flush=True)
        r=np.array(res); m=np.median(r,0); print("   middle values: score %.4f centre %s side %.2f ratio %.4f | spread of side %.2f | shape's sides %s, their middle %s"%(m[0],m[1:4].round(2).tolist(),m[4],m[5],r[:,4].std(),(hi-lo).round(1).tolist(),((hi+lo)/2).round(1).tolist()))
        c,s=m[1:4],m[4]; k=key(Q,c,s,*WAY[n],10); print("   order left at each halving (share of pairs in the same box that the next cut puts the wrong way; 0.5 = none):")
        N=len(Q); rg=np.random.default_rng(0)
        for L in range(1,11):
            K=key(Q,c,s,*WAY[n],L); pk=K>>3; ch=np.r_[True,pk[1:]!=pk[:-1]]
            g=np.argsort(pk,kind="stable"); gp=pk[g]; i=rg.integers(0,N,600000); lo=np.searchsorted(gp,gp[i],"left"); hi=np.searchsorted(gp,gp[i],"right"); j=(lo+rg.random(len(i))*(hi-lo)).astype(int); a=np.minimum(g[i],g[j]); b=np.maximum(g[i],g[j]); d=K[a]!=K[b]; u,cn=np.unique(pk,return_counts=True)
            print("     halving %2d, box side %7.2f: %.3f wrong of %6d pairs | full boxes %6d, points in a typical one %d"%(L,s/2**L,(K[a][d]>K[b][d]).mean(),d.sum(),len(np.unique(K)),np.median(np.unique(K,return_counts=True)[1])))
