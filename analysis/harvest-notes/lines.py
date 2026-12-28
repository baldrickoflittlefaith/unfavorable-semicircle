import numpy as np
from scipy.signal import resample_poly
NOTES=[(4.38,6.92,50.9),(6.92,8.36,126.6),(8.36,11.89,52.9),(11.89,14.19,310.5),(14.19,16.39,154.4),(16.39,18.66,91.5),(18.66,20.89,311.4),(20.89,22.71,124.7),(22.71,27.03,33.5),(27.03,29.7,128.0),(29.7,32.33,88.1)]
def path(order=None):
    "the notes one after another: (start, end, pitch in half semitones); order = another order of the same notes"
    N=[NOTES[i] for i in order] if order is not None else NOTES; o=[]; t=0
    for a,b,f in N: o.append((t,t+b-a,24*np.log2(f/33.5))); t+=b-a
    return o
def picture(x,r,hop,lo,nb,win):
    "strength by time and pitch: half-semitone steps from lo Hz; evened out against the pitches within a third either side, then every moment cut to 0..1"
    n=int(win*r); h=int(round(hop*r)); nf=max(4096,1<<int(np.ceil(np.log2(n*2)))); w=np.hanning(n); f=np.fft.rfftfreq(nf,1/r); c=lo*2**(np.arange(nb)/24); L=[np.searchsorted(f,(q*2**(-1/48),q*2**(1/48))) for q in c]; J=range(0,len(x)-n+1,h); out=np.zeros((nb,len(J)),np.float32)
    for j0 in range(0,len(J),2000):
        X=np.array([x[i:i+n]*w for i in J[j0:j0+2000]]); P=np.abs(np.fft.rfft(X,nf))**2; C=np.cumsum(np.c_[np.zeros(len(P)),P],1); q=np.array([(C[:,max(b,a+1)]-C[:,a])/(max(b,a+1)-a) for a,b in L])
        lg=10*np.log10(q+1e-20); med=np.array([np.median(lg[max(0,i-10):i+11],0) for i in range(nb)]); out[:,j0:j0+q.shape[1]]=np.clip((lg-med-3)/15,0,1)
    out=np.maximum(out,np.maximum(np.roll(out,1,0)*(np.arange(nb)>0)[:,None],np.roll(out,-1,0)*(np.arange(nb)<nb-1)[:,None]))   # a quarter-tone either side allowed
    return np.c_[np.zeros(nb,np.float32),np.cumsum(out-out.mean(1,keepdims=True),1,dtype=np.float64).astype(np.float32)]
def search(C,hop,base,P,speeds,shifts,coupled=None):
    """C cumulative picture; base = half-semitone row of 33.5 Hz; speeds = times as long; shifts in half semitones. Best mean strength with speed, shift, place. Every tone must be on the picture."""
    nb,T=C.shape; best=(-9,0,0,0); tot=P[-1][1]
    for s in speeds:
        E=[(int(round(a*s/hop)),int(round(b*s/hop))) for a,b,_ in P]; m=T-E[-1][1]
        if m<1 or min(b-a for a,b in E)<1: continue
        SH=shifts if coupled is None else [int(round(-24*np.log2(s)))+d for d in coupled]; r=np.array([int(round(base+p)) for _,_,p in P]); SH=[q for q in SH if (r+q).min()>=0 and (r+q).max()<nb]
        if not SH: continue
        a0=np.array(SH); v=np.zeros((len(SH),m),np.float32)
        for (a,b),k in zip(E,r): v+=C[a0+k][:,b:b+m]-C[a0+k][:,a:a+m]
        k=int(v.argmax()); q=v.flat[k]/E[-1][1]
        if q>best[0]: best=(float(q),float(s),SH[k//m]/2,k%m*hop)
    return best
