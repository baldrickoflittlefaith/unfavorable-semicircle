"""distort.py : CREM's measures and the two kinds of distortion of CHECKS.txt, 2. Sounds are one channel at 44100 a second"""
import sys,os,subprocess,numpy as np
from scipy.signal import resample_poly,butter,sosfiltfilt
from fractions import Fraction
SR=44100; EDGE=np.array([60,120,240,360,500,700,1000,1400,2000,2800,4000,5600,8000,11000,16000,20000])
BANDS=[24,19,15,12,10,8,7,6,5,4,3,2]; SNR=[float(os.environ.get("SNR0",0))-1.5*i for i in range(12)]
def load(p,a,b):
    q=subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(a),"-i",p,"-t",str(b-a),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout; return np.frombuffer(q,np.float32).astype(float)
def frames(x,n,h): k=1+(len(x)-n)//h; return x[np.arange(n)[None]+h*np.arange(k)[:,None]]
def power(x): return np.abs(np.fft.rfft(frames(x,2048,1024)*np.hanning(2048)))**2
FQ=np.fft.rfftfreq(2048,1/SR)
def smooth(p):
    """power in windows a sixth of an octave wide on either side"""
    return np.array([p[(FQ>=f/1.12)&(FQ<=f*1.12)].mean() if f>0 else p[0] for f in FQ])
def loudquiet(x):
    P=power(x); t=P[:,(FQ>60)&(FQ<8000)].sum(1); return smooth(P[t>=np.median(t)].mean(0)),smooth(P[t<=np.percentile(t,10)].mean(0))
def voiced(x):
    """share of the louder half of 40 ms frames whose autocorrelation between 70 and 400 Hz tops 0.5"""
    X=frames(resample_poly(x,160,441),640,320); e=(X**2).mean(1); w=np.hanning(640); X=X[e>np.median(e)]*w; A=np.fft.irfft(np.abs(np.fft.rfft(X,1280))**2); v=np.fft.irfft(np.abs(np.fft.rfft(w,1280))**2); r=A[:,40:229]/v[40:229]/(A[:,:1]/v[0]); return float((r.max(1)>.5).mean())
def crest(x): return float(20*np.log10(np.abs(x).max()/np.sqrt((x**2).mean())))
def measure(x):
    e=10*np.log10((frames(x,2205,1102)**2).mean(1)+1e-12); q=np.percentile(e,[5,50,95]); P=power(x); t=P.sum(1); lo=P[t<=np.percentile(t,10)].mean(0); hi=P[t>=np.median(t)].mean(0); s=hi.sum()
    db=lambda v:[round(float(10*np.log10(v[(FQ>=a)&(FQ<b)].sum()/s+1e-12)),1) for a,b in zip(EDGE[:-1],EDGE[1:])]
    return dict(crest_db=crest(x),pause_below_loud_db=float(q[2]-q[0]),middle_below_loud_db=float(q[2]-q[1]),voiced=voiced(x),loud=db(hi),quiet=db(lo))
def filt(x,g): return np.fft.irfft(np.fft.rfft(x)*np.interp(np.fft.rfftfreq(len(x),1/SR),FQ,g),len(x))
def speed(x,f):
    """f above 1: faster and higher, as a tape"""
    r=Fraction(1/f).limit_denominator(200); return resample_poly(x,r.numerator,r.denominator)
def shape(x,want): h,_=loudquiet(x); return filt(x,np.sqrt(want/np.maximum(h,h.max()*1e-6)))
def noise(n,like,rng): y=filt(rng.standard_normal(n),np.sqrt(like)); return y/np.sqrt((y**2).mean())
def loudrms(x): e=(frames(x,2205,1102)**2).mean(1); return np.sqrt(e[e>=np.median(e)].mean())
def limit(x,want):
    """hard limiting until peak over mean level is not above CREM's"""
    if crest(x)<=want: return x
    a,b=0.,np.abs(x).max()
    for _ in range(40):
        c=(a+b)/2
        if crest(np.clip(x,-c,c))>want: b=c
        else: a=c
    return np.clip(x,-a,a)
def vocode(x,N,rng):
    e=np.geomspace(80,8000,N+1); y=np.zeros_like(x); lp=butter(2,30,fs=SR,output="sos")
    for a,b in zip(e[:-1],e[1:]):
        s=butter(3,[a,b],"band",fs=SR,output="sos"); v=np.maximum(sosfiltfilt(lp,np.abs(sosfiltfilt(s,x))),0); z=sosfiltfilt(s,rng.standard_normal(len(x))); y+=v*z/np.sqrt((z**2).mean())
    return y
def distort(x,kind,step,crem,seed):
    """crem = (spectrum of its louder half, spectrum of its pauses, crest)"""
    want,like,cr=crem; rng=np.random.default_rng([seed,"AB".index(kind)]); db=SNR[step] if kind=="A" else 6.
    y=x if kind=="A" else vocode(x,BANDS[step],rng); y=shape(y,want); y=y+noise(len(y),like,rng)*loudrms(y)*10**(-db/20); y=limit(y,cr); return y/np.abs(y).max()*.7
