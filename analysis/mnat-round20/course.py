"""course.py : pitch without gaps. Path through octave-folded pitch (240 steps an octave), scored by the row of multiples in the evened spectrum."""
import numpy as np
from numpy.fft import rfft
B=240; R=11025; N=2048; H=551
F0=45*2**(np.arange(B*2)/B)     # 45 to 180 Hz, two octaves, folded afterwards
f=np.fft.rfftfreq(N*4,1/R); df=f[1]
def spec(x):
    w=np.hanning(N); n=(len(x)-N)//H; P=np.empty((n,int(1500/df)),np.float32)
    for i in range(n): P[i]=np.log(np.abs(rfft(x[i*H:i*H+N]*w,N*4))[:P.shape[1]]+1e-4*(np.abs(x[i*H:i*H+N]).max()+1e-9)*N/4)
    k=int(160/df); c=np.cumsum(np.pad(P,((0,0),(k,k+1)),mode='edge'),1); return P-(c[:,2*k:-1]-c[:,:-2*k-1])[:,:P.shape[1]]/(2*k)
def score(P):
    Q=np.zeros((len(P),len(F0)),np.float32)
    for j,p in enumerate(F0):
        n=np.arange(1,9); n=n[n*p<1400]; a=np.rint(n*p/df).astype(int); b=np.rint((n+.5)*p/df).astype(int)
        w=1/np.sqrt(n); Q[:,j]=((P[:,a]-P[:,b])*w).sum(1)/w.sum()
    return np.maximum(Q[:,:B],Q[:,B:])
def path(Q,cost=.02,mx=24):
    n,b=Q.shape; best=Q[0].copy(); back=np.zeros((n,b),np.int16); sh=np.arange(-mx,mx+1); pen=np.minimum(np.abs(sh)*cost,.25)
    for t in range(1,n):
        C=np.stack([np.roll(best,s)-pe for s,pe in zip(sh,pen)]); j=C.max(0); jump=best.max()-.6; a=C.argmax(0)
        src=(np.arange(b)-sh[a])%b; u=j<jump; src[u]=best.argmax(); back[t]=src; best=np.where(u,jump,j)+Q[t]
    o=np.empty(n,int); o[-1]=best.argmax()
    for t in range(n-1,0,-1): o[t-1]=back[t,o[t]]
    return o
def course(x): return path(score(spec(x)))      # steps of 1/240 octave, folded; 5 ms*10 apart
def made(rng,T=60,pitch=None):
    """a row of multiples that holds and steps, cut at 2,200 Hz, overloaded. Gives sound and true pitch (Hz) by sample"""
    n=T*R; q=np.empty(n); i=0; v=rng.uniform(-3,3)
    if pitch is None:
        while i<n:
            L=int(R*rng.exponential(.4)+R*.08); q[i:i+L]=70*2**(v/12); i+=L; v=np.clip(v+rng.normal(0,.6),-5,5)
    else: q=pitch
    ph=np.cumsum(q)/R; x=np.zeros(n); t=np.arange(n)/R
    for k in range(1,5):
        a=np.interp(t,np.arange(0,T+3,1.5),rng.uniform(0,1,len(np.arange(0,T+3,1.5))))*(1.3 if k==2 else .8/k); x+=a*np.sin(2*np.pi*k*ph+rng.uniform(0,6))
    x=np.clip(x*2,-1,1); X=rfft(x); X[np.fft.rfftfreq(n,1/R)>2200]=0; x=np.fft.irfft(X,n); return x+rng.normal(0,.01,n),q
