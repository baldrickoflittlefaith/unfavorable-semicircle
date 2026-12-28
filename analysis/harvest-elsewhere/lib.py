"""Shared. numpy, scipy."""
import os,sys,subprocess,numpy as np; from scipy.fft import rfft,irfft,next_fast_len; from scipy.signal import resample; from scipy.ndimage import uniform_filter1d
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; R=2000; N=1<<18; NP=20000; HOP=N-NP; NB=40; NF=4096; W=os.environ["HE"]+"/"
def smooth(a,h): c=np.cumsum(np.r_[np.zeros(1),a]); i=np.arange(len(a)); lo=np.maximum(i-h,0); hi=np.minimum(i+h+1,len(a)); return (c[hi]-c[lo])/(hi-lo)
def flat(X,n,lo=40,hi=950):
    """evens out every pitch (over 5 Hz either side), nothing over 4 times the usual"""
    f=np.arange(len(X))*R/n; h=max(2,int(5*n/R)); m=np.sqrt(smooth(np.abs(X).astype(float)**2,h))+1e-20; Y=X/m; a=np.abs(Y); Y=Y*np.minimum(1,4/np.maximum(a,1e-9)); Y[(f<lo)|(f>hi)]=0; return Y.astype(np.complex64)
def env(y,floor): return y/np.sqrt(uniform_filter1d(y.astype(float)**2,R//2)+floor**2)
def clean(x):
    """one block of N points at 2,000 a second -> evened in pitch and time; silence stays silent"""
    n=len(x); r0=np.sqrt((x.astype(float)**2).mean()); 
    if r0<1e-5: return None
    on=uniform_filter1d(x.astype(float)**2,R//2)>(3e-5)**2; y=irfft(flat(rfft(x),n),n); return (env(y,.1*y.std())*on).astype(np.float32)
def residue(l,r):
    n=len(l); L,Q=rfft(l),rfft(r); h=int(5*n/R); a=smooth(np.abs(L).astype(float)**2,h)+1e-12; c=smooth((Q*np.conj(L)).astype(np.complex128),h); return irfft(Q-c/a*L,n).astype(np.float32)
def recording(k): z=np.load(os.environ["HM"]+"/avg_%s.npz"%k); x=z["avg"].astype(float); n=z["n"]; e=np.flatnonzero(n>0); return x[:e[-1]+1]/20000
# ---- loudness by pitch, 4 times a second
MID=250*2**(np.arange(NB+1)/12); LOW=np.geomspace(12,200,NB+1); LOW=np.maximum(LOW,12+np.arange(NB+1)*1.0)
def _b(ed,rate): f=np.fft.rfftfreq(NF,1/rate); lo=np.searchsorted(f,ed[:-1]); return lo,np.maximum(np.searchsorted(f,ed[1:]),lo+1)
BM=_b(MID,8000); BL=_b(LOW,2000); H0=np.hanning(NF).astype(np.float32)
def power(x,rate,low):
    """rows of 1/4 s x 40 pitches, log power, three looks a row. 8,000 a second for the middle range, 2,000 for the low one (window 2 s)"""
    hop=rate/12; m=int((len(x)-NF)/hop)+1; m=m//3*3
    if m<12: return np.zeros((0,NB),np.float32)
    lo,hi=BL if low else BM; st=(np.arange(m)*hop).astype(int); E=np.empty((m,NB),np.float32); w=np.lib.stride_tricks.sliding_window_view(x,NF)
    for a in range(0,m,1500): c=np.cumsum(np.pad(np.abs(rfft(w[st[a:a+1500]]*H0,axis=1))**2,((0,0),(1,0))).astype(float),1); E[a:a+1500]=(c[:,hi]-c[:,lo])/(hi-lo)
    return E.reshape(-1,3,NB).mean(1)
def feat(E):
    if len(E)<8: return None
    Y=np.log(E+1e-7); w=13; on=(E.mean(1)>1e-4).astype(float); k=uniform_filter1d(on,w,mode="constant"); Y=(Y-uniform_filter1d(Y*on[:,None],w,axis=0,mode="constant")/np.maximum(k,1e-3)[:,None])*on[:,None]; Y-=Y.mean(1,keepdims=True); return np.clip(Y/(np.sqrt((Y*Y).sum(0)/max(on.sum(),1))+1e-2),-3,3).astype(np.float32)
