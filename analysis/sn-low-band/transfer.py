"""Step 4a. The filter between ⊕RATE and ⊕BROTHER 16, left sides. python -B transfer.py"""
from lib import *; from scipy.signal import fftconvolve,resample_poly,butter,sosfiltfilt,welch
fs=11025; b=resample_poly(load(16)[0].astype(float),1,4); r=resample_poly(load("RATE")[0][:230*SR].astype(float),1,4); bp=butter(4,[60,2200],"band",fs=fs,output="sos")
def speed(s): t=np.arange(int(len(r)/s)-8)*s; i=t.astype(int); u=resample_poly(r,4,1); return np.interp(t*4,np.arange(len(u)),u)     # played s times faster
def even(x):                                                                 # loudness made equal at all pitches, only for finding the place
    f,p=welch(x,fs,nperseg=2048); n=1<<int(np.ceil(np.log2(len(x)))); X=np.fft.rfft(x,n); g=np.interp(np.fft.rfftfreq(n,1/fs),f,1/np.sqrt(p+p.max()*1e-6)); return sosfiltfilt(bp,np.fft.irfft(X*g,n)[:len(x)])
def best(p,q):
    n=len(p); p=p-p.mean(); c=fftconvolve(q,p[::-1],"valid"); s=np.cumsum(np.r_[0,q*q]); k=c/np.sqrt(np.maximum(s[n:]-s[:-n],1e-9)*(p@p)); i=abs(k).argmax(); return i,k[i]
eb=even(b); n=int(.45*fs); res=[]
for s in np.arange(1.128,1.1365,.0005):
    q=even(speed(s)); v=[abs(best(eb[int(t*fs):int(t*fs)+n],q)[1]) for t in range(12,80,6)]; res.append((np.mean(v),s)); print("speed %.4f mean likeness %.3f"%(s,np.mean(v)),flush=True)
s=max(res)[1]; q=speed(s); eq=even(q); w=np.hanning(n); num=pr=pb=0; tot=ok=0; K=[]; Z=1<<14
for t in np.arange(8,178,.45):
    a=int(t*fs)
    if a+n>len(b) or b[a:a+n].std()<.01: continue
    tot+=1; i,k=best(eb[a:a+n],eq); K.append(k)
    if k<.6: continue
    ok+=1; X=np.fft.rfft(q[i:i+n]*w,Z); Y=np.fft.rfft(b[a:a+n]*w,Z); num=num+Y*X.conj(); pr=pr+abs(X)**2; pb=pb+abs(Y)**2
print("best speed %.4f; pieces of 0.45 s"%s,tot,"laid at 0.6 or more",ok,"middle likeness %.3f"%np.median(K)); f=np.fft.rfftfreq(Z,1/fs); H=num/pr; C=abs(num)**2/pr/pb; np.savez(W/"H.npz",f=f,H=H,C=C); g=20*np.log10(abs(H)+1e-9)
m=lambda a,b:(np.median(g[(f>a)&(f<b)]),np.median(C[(f>a)&(f<b)])); print("250-350 Hz gain %.1f coherence %.2f"%m(250,350)," 380-470 Hz gain %.1f coherence %.2f"%m(380,470)); print("Hz, gain dB, coherence, phase in degrees")
for x in list(range(20,500,20))+list(range(500,1500,50))+list(range(1500,2700,100)): i=(f>x-6)&(f<x+6); print("%5d %6.1f %.2f %5.0f"%(x,np.median(g[i]),np.median(C[i]),np.degrees(np.angle(H[i].sum()))))
