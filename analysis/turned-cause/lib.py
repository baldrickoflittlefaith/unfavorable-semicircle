"""Shared parts.   Run from the project folder: OMP_NUM_THREADS=1 nice PY -B analysis/turned-cause/NAME.py"""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
D="analysis/turned-cause/"; N=250; IDX=np.floor(np.arange(49342)*19/15+.35+1e-9).astype(int)
def rgb(c): y,u,w=[(c[:,i]-o)*255/s for i,(o,s) in enumerate(((16,219),(128,224),(128,224)))]; return np.stack([y+1.402*w,y-.344136*u-.714136*w,y+1.772*u],1)
def video(n): g=np.full((N*N,3),np.nan); g[IDX]=rgb(np.load(D+n+".npy").astype(float)[:,:,1]); return g.reshape(N,N,3)
def copy2022(): return np.asarray(Image.open("sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).astype(float)
def surround(b,s=4): ok=np.isfinite(b).astype(float); f=np.nan_to_num(b); w=G(np.pad([[1.]],30),s).max(); return (G(f,s)-w*f)/np.maximum(G(ok,s)-w*ok,1e-3)
def less(b,s=4): return b-surround(b,s)
def orb(n=N): i=np.arange(n*n).reshape(n,n); return np.minimum.reduce([np.rot90(i,k) for k in range(4)])
L=orb(); HALF=np.random.default_rng(22).random(N*N)[L]<.5
def cor(u,v,m=None): k=np.isfinite(u)&np.isfinite(v); k=k if m is None else k&m; a,b=u[k]-u[k].mean(),v[k]-v[k].mean(); return (a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum())
def err(u,v,m=None,lab=None,reps=200):
    "error of the likeness by random signs of whole orbits"
    k=np.isfinite(u)&np.isfinite(v); k=k if m is None else k&m; a,b=u[k]-u[k].mean(),v[k]-v[k].mean(); q=np.bincount((L if lab is None else lab)[k],a*b); q=q[q!=0]; return np.sqrt((q*q).sum())/np.sqrt((a*a).sum()*(b*b).sum())
def show(u,v,m=None): return "%.3f+-%.3f"%(cor(u,v,m),err(u,v,m))
def chans(a): return {"R":a[...,0],"G":a[...,1],"B":a[...,2],"brightness":a.max(2),"R-G":a[...,0]-a[...,1],"G-B":a[...,1]-a[...,2]}
