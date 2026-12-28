"""Looked at after others.py: RELOCK (LOCK's picture) and its own quarter turn   -> relock.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed","analysis/turned"]
import numpy as np, pictures; from scipy.ndimage import gaussian_filter as G
A=pictures.pictures(); y,x=np.mgrid[:250,:250]-124.5; rad=np.hypot(y,x)
def less(b,s): ok=np.isfinite(b); f=np.where(ok,b,0); return np.where(ok,b-G(f,s)/np.maximum(G(ok.astype(float),s),1e-3),np.nan)
def like(u,v,m=None): k=np.isfinite(u)&np.isfinite(v); k=k if m is None else k&m; return np.corrcoef(u[k],v[k])[0,1]
for n in ("RELOCK","LOCK"):
    b=A[n].astype(float).max(2); print(n,"shown %.3f"%np.isfinite(b).mean())
    for s in (1,2,4,8):
        z=less(b,s); print("  less surroundings of",s,"| turn 1, 2, 3: %.3f %.3f %.3f"%tuple(like(z,np.rot90(z,t)) for t in (1,2,3)),"| turn 1 moved by one: ",*[round(like(z,np.roll(np.rot90(z),d,(0,1))),3) for d in ((0,1),(1,0),(0,-1),(-1,0))])
    z=less(b,4); print("  by distance from the middle (turn 1 / turn 2):",[(r,round(like(z,np.rot90(z),(rad>=r)&(rad<r+25)),3),round(like(z,np.rot90(z,2),(rad>=r)&(rad<r+25)),3)) for r in range(0,175,25)])
    lit=np.where(np.isfinite(b),(b>30).astype(float),np.nan); print("  lit or not:",*[round(like(less(lit,4),np.rot90(less(lit,4),t)),3) for t in (1,2,3)])
    q=[like(np.where((np.sign(y)==sy)&(np.sign(x)==sx),z,np.nan),np.rot90(z)) for sy in (-1,1) for sx in (-1,1)]; print("  quarters",np.round(q,3))
    k=np.isfinite(b); print("  pattern of shown pixels against its turn: %.3f %.3f"%(like(k.astype(float),np.rot90(k).astype(float)) if k.std() else 0,like(k.astype(float),np.rot90(k,2).astype(float)) if k.std() else 0))
    for i in range(3): c=A[n].astype(float)[...,i]; print("  channel","RGB"[i],*[round(like(less(c,4),np.rot90(less(c,4),t)),3) for t in (1,2,3)],end="")
    c=A[n].astype(float); print("\n  red - green",*[round(like(less(c[...,0]-c[...,1],4),np.rot90(less(c[...,0]-c[...,1],4),t)),3) for t in (1,2)])
