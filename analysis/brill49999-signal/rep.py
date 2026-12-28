import numpy as np
from scipy import signal
S=__import__("os").environ["B49999"]+"/"; a=np.memmap(S+"a.f32","<f4").reshape(-1,2)
b=np.stack([signal.resample_poly(np.array(a[:,c]),1,10) for c in (0,1)]); sos=signal.butter(6,[100,1000],"bandpass",fs=4410,output="sos"); b=signal.sosfiltfilt(sos,b,axis=1).astype("f4"); np.save(S+"b4410.npy",b)
n=4*4410; N=b.shape[1]; M=1<<23; F=[np.fft.rfft(x,M) for x in b]; E=[np.sqrt(np.maximum(np.convolve(x**2,np.ones(1),"same").cumsum()[n-1:]-np.r_[0,(x**2).cumsum()[:-n]],1e-6)) for x in b]
rng=np.random.default_rng(0)
def best(p,c,t=None):
    q=np.fft.irfft(F[c]*np.conj(np.fft.rfft(p,M)),M)[:N-n+1]/E[c]/np.linalg.norm(p); q=np.abs(q)
    if t is not None: q[max(0,t-n):t+n]=0
    i=q.argmax(); return q[i],i/4410
for T in range(0,1318,10):
    s=T*4410; p=b[1,s:s+n]; P=np.fft.rfft(p); z=np.fft.irfft(np.abs(P)*np.exp(2j*np.pi*rng.random(len(P))),n).astype("f4")
    r=[best(p,1,s),best(p[::-1],1),best(p,0),best(p[::-1],0),best(z,1),best(z,0)]
    print("%4d "%T+"  ".join("%.2f@%7.2f"%v for v in r), "  <<" if max(v[0] for v in r[:4])>.3 else "",flush=True)
