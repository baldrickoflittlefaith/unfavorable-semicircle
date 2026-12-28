# DUAL comes from its raw colours, not the gallery picture, whose contrast was stretched.
# Written separately: are DUAL's and FEND's points in box-by-box order in a cube?  python -B lead_check.py > lead_check.txt
import numpy as np, itertools
from PIL import Image
from scipy.optimize import minimize
D=np.asarray(Image.open("analysis/dual-layers/dual-raw-769x769.png").convert("RGB")).reshape(-1,3).astype(float); F=np.load("analysis/ramps/work/fend.npy")[100000:].astype(float)
def wrong(P,o,side,perm,flip,rng,m=200000,depth=6):
    q=np.clip((P-o)/side,0,.999999)
    if any(flip): q=np.where(flip,1-q-1e-9,q)
    k=np.zeros(len(P),np.int64); c=(q*2**depth).astype(np.int64)
    for b in range(depth-1,-1,-1):
        for a in perm: k=k*2+(c[:,a]>>b&1)
    i,j=np.sort(rng.integers(0,len(P),(2,m)),0); return ((k[i]>k[j])+.5*(k[i]==k[j])).mean()
for n,P in (("DUAL",D),("FEND, after its first 100,000",F)):
    lo,hi=P.min(0),P.max(0); mid=(lo+hi)/2; big=(hi-lo).max(); R=[]
    for perm in itertools.permutations(range(3)):
        for flip in itertools.product((0,1),repeat=3): R.append((wrong(P,mid-big*1.111/2,big*1.111,perm,np.array(flip,bool),np.random.default_rng(1),60000),perm,flip))
    R.sort(); e,perm,flip=R[0]; f=np.array(flip,bool)
    g=minimize(lambda v:wrong(P,v[:3],v[3],perm,f,np.random.default_rng(1),60000),np.r_[mid-big*1.111/2,big*1.111],method="Nelder-Mead",options=dict(xatol=.2,fatol=1e-4,maxiter=250)); v=g.x
    print(f"{n}: longest side {big:.0f}; order red/green/blue {perm} reversed {flip}; next best order {R[1][0]:.3f}; best cube side {v[3]:.1f} = {v[3]/big:.3f} x longest side; wrong pairs, fresh sample {wrong(P,v[:3],v[3],perm,f,np.random.default_rng(9)):.4f}; same cube, points shuffled {wrong(np.random.default_rng(3).permutation(P),v[:3],v[3],perm,f,np.random.default_rng(9)):.3f}")
print("\nThe first FEND line above guessed the cube from the shape's edges, but FEND stops early, so its cube reaches past them. With the reported cubes, and the same cubes moved:")
F=np.load("analysis/ramps/work/fend.npy")[29404:].astype(float); r=np.random.default_rng(5)
for n,P,c,s,f in (("DUAL",D,(124.05,127.8,60.82),251.3,(0,0,1)),("FEND, last 90%",F,(127.69,127.44,98.19),284.,(0,0,0))):
    f=np.array(f,bool); w=lambda c,s:wrong(P,np.array(c)-s/2,s,(0,1,2),f,np.random.default_rng(9)); z=[w(np.array(c)+(v:=r.normal(size=3))/np.linalg.norm(v)*15,s) for _ in range(30)]
    print(f"  {n}: {w(c,s):.4f}; cube moved 15 levels in 30 directions: best {min(z):.3f}, middle {np.median(z):.3f}")
    k=(((P-np.array(c))/s+.5)*2).astype(int); 
