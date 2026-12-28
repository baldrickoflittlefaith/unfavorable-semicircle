"""When are the points on the wrong side of the first cuts posted? (looked at afterwards, no mark)"""
import sys; sys.path.insert(0,"analysis/point-order")
from cube import *
for n,c,s in (("dual",(124.05,127.8,60.82),251.3),("locus-piece",(-97.69,120.39,-103.33),158.1),("fend-rest",(127.69,127.44,98.19),284.)):
    Q=load(n)@frame(n).T; k=key(Q,np.array(c),s,*WAY[n],1); N=len(k); st=np.r_[0,np.cumsum(np.bincount(k,minlength=8))]; now=np.searchsorted(st,np.arange(N),"right")-1
    print(n,"octant sizes",np.bincount(k,minlength=8).tolist()); w=k!=now; print("   out of place",w.mean().round(4)); 
    # smooth majority octant in time
    e=np.linspace(0,N,41).astype(int); print("   per 40th of the time: octants present over 3%:",[ "".join(str(o) for o in range(8) if (k[a:b]==o).mean()>.03) for a,b in zip(e[:-1],e[1:])])
    m=[np.bincount(k[i:i+50],minlength=8).argmax() for i in range(0,N-49,50)]; r=[]; 
    for i,x in enumerate(m):
        if not r or r[-1][0]!=x: r.append([int(x),i*50])
    print("   changes of octant (groups of 50 points):",len(r),r[:60])
    purity=np.mean([(k[i:i+50]==x).mean() for i,x in zip(range(0,N-49,50),m)]); print("   groups pure on average %.4f"%purity)
