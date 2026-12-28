"""Shared parts.   Run from the project folder: OMP_NUM_THREADS=1 nice PY -B analysis/bring-unmixed/NAME.py"""
import numpy as np
LV=np.array([0,48,107,148,207,255.])
def rgb(e=0):
    c=np.load("analysis/bring-unmixed/colours.npy").astype(float)[e,:,:,1]; y=(c[:,0]-16)*255/219; u=(c[:,1]-128)*255/224; w=(c[:,2]-128)*255/224
    return np.stack([y+1.402*w,y-.344136*u-.714136*w,y+1.772*u],1)
def lay(v,start=3,W=147):
    g=np.full((W*W,3),np.nan); k=np.arange(len(v))*2-start; ok=(k>=0)&(k<W*W); g[k[ok]]=v[ok]; return g.reshape(W,W,3)
def orbits(P):
    "n x 4 x 3: pixel, and the pixels that stand on it after 1, 2, 3 turns (np.rot90)"
    n=P.shape[0]; h=n//2; R=[np.rot90(P,k) for k in range(4)]; y,x=np.mgrid[:n,:n]-h; first=(y<0)&(x<=0)&np.isfinite(P[...,0]); return np.stack([r[first] for r in R],1), np.stack([y[first],x[first]],1)
def halves(n): 
    a=np.zeros(n,bool); a[np.random.default_rng(1).permutation(n)[:n//2]]=True; return a
def step(v): return abs(v[...,None]-LV).argmin(-1)
