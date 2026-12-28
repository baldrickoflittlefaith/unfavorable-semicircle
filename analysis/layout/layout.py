"""Shared code: load colours, align a season to a raster of width W, allowing lost videos.  Paths: DATA = tab.npz"""
import numpy as np,ctypes,os,subprocess
H=os.path.dirname(os.path.abspath(__file__)); so=os.environ.get('ALIGN_SO','/tmp/ufsc_align.so')
if not os.path.exists(so) or os.path.getmtime(so)<os.path.getmtime(H+'/align.c'):
    subprocess.check_call(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','-o',so,H+'/align.c','-lm'])
C=ctypes.CDLL(so); f=ctypes.c_float; i=ctypes.c_int; P=ctypes.c_void_p
for q in (C.forward,C.refine): q.restype=ctypes.c_double; q.argtypes=[i,P,i,i,i,i,P,P,f,f,f,f,P]
def load(path):
    z=np.load(path); return {k:z[k] for k in ('season','rgb','num','t','ch')}
def noise(rgb,lag,span=5):
    """scale so that a matched pixel costs about 1.5 (sum over 3 channels / 2 sigma^2)"""
    d=((rgb[lag:]-rgb[:-lag])**2).sum(1); d2=((rgb-rgb.mean(0))**2).sum(1).mean(); return max(np.median(d),.05*d2)/2
def align(rgb,W,G,q=0.03,K=3,KM=12,s2=None,cap=6.,dec=.6,side=.3,iters=12,ref=True,tail=.1,bonus=None):
    x=np.ascontiguousarray(rgb,np.float32)/np.sqrt(s2).astype(np.float32); n=len(x)
    # penalty: a run of k losses; geometric tail `tail`
    pen=np.r_[0,-np.log(q/(1-q))-np.log(1-tail)-np.arange(KM)*np.log(tail)].astype(np.float32)
    bon=np.zeros(n,np.float32) if bonus is None else np.ascontiguousarray(bonus,np.float32)
    g=np.zeros(n,np.int32); none=cap*.5
    a=lambda F:F(n,x.ctypes.data,W,K,G,KM,pen.ctypes.data,bon.ctypes.data,cap,dec,side,none,g.ctypes.data)
    c0=a(C.forward); c=[c0]; g0=g.copy()
    if ref:
        for _ in range(iters):
            old=g.copy(); c.append(a(C.refine))
            if (old==g).all(): break
    return g,g0,c
def gaps(g): j=np.flatnonzero(np.diff(g)); return j+1,np.diff(g)[j]
def picture(rgb,g,W,fill=(255,0,255)):
    p=np.arange(len(g))+g; h=p[-1]//W+1; A=np.empty((h*W,3),np.uint8); A[:]=fill; A[p]=np.clip(rgb,0,255); return A.reshape(h,W,3)
def pause(t,m):
    """sum of m intervals centred on each video's preceding interval, relative to the local median interval"""
    d=np.r_[np.nan,np.diff(t)].astype(float); n=len(d); d[0]=np.nanmedian(d); k=np.lib.stride_tricks.sliding_window_view(np.pad(d,100,'reflect'),201); r=np.maximum(np.median(k,1),1)
    return np.convolve(np.pad(d,m//2,'edge'),np.ones(m),'valid')/m/r
def fit(u,gap,lo=-1.,hi=5.,bins=120,bw=.12):
    """log ratio table of pause density at gaps against elsewhere"""
    x=np.linspace(lo,hi,bins); K=lambda v:np.exp(-.5*((x[:,None]-np.clip(v,lo,hi)[None])/bw)**2).sum(1)/len(v); a=K(u[gap]);b=K(u[~gap]); e=.03/(hi-lo)*bw*2.5
    return x,np.log((a+e)/(b+e))
