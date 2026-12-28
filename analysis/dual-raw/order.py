# usage: python order.py > order.txt      CHECKS.txt, 9: does a flatter box sort the points better than a cube?
import sys; sys.path.insert(0,"analysis/dual-raw")
from rawdual import *
from scipy.optimize import minimize
X=P.astype(float); lo,hi=np.percentile(X,.02,0),np.percentile(X,99.98,0); print("range used, 0.02 to 99.98%% of points: red %.0f-%.0f, green %.0f-%.0f, blue %.0f-%.0f; sides"%(lo[0],hi[0],lo[1],hi[1],lo[2],hi[2]),(hi-lo).round().tolist())
def wrong(c,side,f,seed,m=60000,depth=6):
    s=np.array([side,side,side*f]); q=np.clip((X-(np.asarray(c)-s/2))/s,0,.999999); q[:,2]=1-q[:,2]-1e-9; k=np.zeros(len(X),np.int64); z=(q*2**depth).astype(np.int64)
    for b in range(depth-1,-1,-1):
        for a in (0,1,2): k=k*2+(z[:,a]>>b&1)
    i,j=np.sort(np.random.default_rng(seed).integers(0,len(X),(2,m)),0); return ((k[i]>k[j])+.5*(k[i]==k[j])).mean()
C0=np.array([124.05,127.8,60.82]); print("the cube as published: %.4f"%wrong(C0,251.3,1,9,200000))
for f,l in ((1,"cube"),(1/1.93,"box flatter by 1.93"),(.5,"box flatter by 2"),(.75,"box flatter by 1.33"),(1.93,"box deeper by 1.93")):
    B=[]
    for s0 in (240,251.3,262): g=minimize(lambda v:wrong(v[:3],v[3],f,1),np.r_[C0,s0],method="Nelder-Mead",options=dict(xatol=.2,fatol=1e-4,maxiter=200)); B.append((g.fun,g.x))
    v=min(B,key=lambda t:t[0])[1]; print("%-22s fresh sample %.4f   centre %s side %.1f, blue side %.1f"%(l,wrong(v[:3],v[3],f,9,200000),v[:3].round(1).tolist(),v[3],v[3]*f),flush=True)
