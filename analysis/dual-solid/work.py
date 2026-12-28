"""Shared: DUAL's points, its cube, counts per box."""
import sys, os, numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,"..","dual-faces"),os.path.join(H,"..","remesh-order")]
from points import dual
MID=np.array([124.05,127.8,60.82]); SIDE=251.3; FLIP=np.array([1,1,-1.])
if os.environ.get("CUBE")=="E":                          # control "ball" has a cube of its own: Remesh's, from the ball that was put in (dual-faces/unsub.py)
    i,j=np.meshgrid(np.arange(97),np.arange(192),indexing="ij"); t,p=np.pi*(i+.5)/97,2*np.pi*j/192; r=1+.12*np.sin(5*p+.4)*np.sin(t)**2+.08*np.cos(7*t+1); B=np.stack([1.13*r*np.sin(t)*np.cos(p)+.01,1.1*r*np.sin(t)*np.sin(p),.585*r*np.cos(t)],-1).reshape(-1,3)*100; MID=MID+(B.min(0)+B.max(0))/2*FLIP; SIDE=np.ptp(B,0).max()/.9
def unit(p): return (p-MID)*FLIP/SIDE+.5                 # levels -> the cube, 0 to 1, in the order's own axes
def level(u): return (u-.5)*SIDE*FLIP+MID
def tris(W,n="dual"): return dual(W)[:591360].reshape(-1,3,3).astype(float) if n=="dual" else np.load(f"{W}/{n}.npy").astype(float)
def box(u,b): q=(np.clip(u,0,.999999)*2**b).astype(int); return sum((((q[:,0]>>i&1)*4+(q[:,1]>>i&1)*2+(q[:,2]>>i&1))<<(3*i)) for i in range(b))
