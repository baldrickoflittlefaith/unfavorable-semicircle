"""Turns LOCK's sound back into file bytes and draws the cube, ball and star in colour, unstretched.
The sound is taken as the file's bytes, played backwards, through one fixed filter. The filter is learned on the Hearthstone icon, whose bytes are known.
Then each picture is the one that best explains the sound while neighbouring pixels stay alike. The padding bytes are held at 0.
  python3 -I -B analysis/lock-icons/decode.py LOCK.f32 OUTFOLDER"""
import numpy as np, sys
from PIL import Image
from scipy.signal import fftconvolve
from scipy.sparse.linalg import LinearOperator, cg
R=48000; L=96
def load(f): return np.fromfile(f,"<f4").reshape(-1,2)[:,0].astype(float)
def slots(x,start,n,per):
    c=np.r_[0,np.cumsum(x)]; e=start+np.arange(2*n+1)*per/2; return np.diff(np.interp(e,np.arange(len(c)),c))/(per/2)
def icon():
    im=np.asarray(Image.open("sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png").convert("RGBA").resize((256,256),Image.LANCZOS)).astype(float)
    return im[:,::-1][...,[3,0,1,2]].reshape(-1)
def up(b): u=np.zeros(2*len(b)); u[::2]=b; return u
def learn(x):
    b=icon(); lo=50*1024+221; n=88*1024; y=slots(x,8+52*1024*32,n,32); u=up(b[lo:lo+n]-b.mean()); h=n      # first half of 2n slots
    A=np.stack([np.roll(u,k) for k in range(-L,L+1)],1); G=A[L:h].T@A[L:h]; w=np.linalg.solve(G+np.eye(2*L+1)*1e-4*np.trace(G)/(2*L+1),A[L:h].T@(y[L:h]-y[L:h].mean()))
    e=y[h:-L]-A[h:-L]@w; return w,1-e.var()/y[h:-L].var()
def picture(x,w,start,rows,W,c,per,smooth,rounds=4):
    """start = first padding byte (3 bytes a pixel) or first alpha byte (4) in time; gives rows x W x c in time order"""
    P=(W*c+3)//4*4; n=rows*P; y=slots(x,start,n,per); y=y-y.mean(); pad=P-W*c; wt=np.ones(2*n)
    def build(v): b=np.zeros((rows,P)); b[:,pad:]=v.reshape(rows,W*c); return b.reshape(-1)
    def f(v): return fftconvolve(up(build(v)),w,"same")
    def ft(r): return fftconvolve(r,w[::-1],"same")[::2].reshape(rows,P)[:,pad:].reshape(-1)
    def lap(v):
        q=v.reshape(rows,W,c).astype(float); o=np.zeros_like(q)
        for a in (0,1): d=np.diff(q,axis=a)*g[a]; z=[(0,0)]*3; z[a]=(1,1); o-=np.diff(np.pad(d,z),axis=a)
        return o.reshape(-1)
    s2=(w**2).sum(); m=rows*W*c; v=np.zeros(m); g=[1.,1.]
    for k in range(rounds):
        v,_=cg(LinearOperator((m,m),dtype=float,matvec=lambda q:ft(wt*f(q))+smooth*s2*lap(q)+1e-4*s2*q),ft(wt*y),x0=v,maxiter=150)
        r=y-f(v); s=1.48*np.median(abs(r)); wt=1/np.maximum(1,abs(r)/(1.5*s)); q=v.reshape(rows,W,c); g=[]
        for a in (0,1): d=np.sqrt((np.diff(q,axis=a)**2).sum(2,keepdims=True)); t=np.median(d)*2; g.append(1/np.maximum(.5,d/t))     # let real edges stay sharp
    return v.reshape(rows,W,c),1-(wt*r**2).sum()/(wt*y**2).sum()
