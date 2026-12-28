"""Addition H: does LOCK's grain, rather than its picture, repeat after a quarter turn?   -> locknoise.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from lockmix import *
for n in ("LOCK","RELOCK"):
    a=A[n].astype(float); L=orb(250); half=np.random.default_rng(1).random(250*250)[L]<.5; print("H",n)
    for i in range(3):
        x=a[...,i]; s=surround(x); g=np.where(np.isfinite(x),x/np.maximum(s,1),np.nan)
        for t in (1,2):
            c,sc=np.rot90(g,t),np.rot90(s,t); f=lambda m:(lambda k:"%.3f+-%.3f"%(np.corrcoef(g[k],c[k])[0,1],k.sum()**-.5*(2**.5 if t==2 else 1.4)))(m&np.isfinite(g)&np.isfinite(c))
            lo=np.minimum(s,sc); print("  ","RGB"[i],"turn",t,"A",f(half&(lo>30)),"B",f(~half&(lo>30)),"| darker surroundings under 8, 8-15, 15-30, 30-60, over 60:",*[f((lo>=p)&(lo<q)) for p,q in ((0,8),(8,15),(15,30),(30,60),(60,256))])
