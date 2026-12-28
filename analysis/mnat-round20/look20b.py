"""look20b.py WORK : 0 to 1,000 s at 44,100: do the joins stand on a grid of blocks? Moments of change counted by their place in a block, against neighbouring block lengths."""
import sys,numpy as np
from scipy.signal import find_peaks
from numpy.fft import rfft
r=44100; x=np.fromfile(sys.argv[1]+'/gen44a.raw','<f4').reshape(-1,2)
h=128; N=2048; w=np.hanning(N)
for c in (0,1):
    s=x[:,c]; F=np.empty(((len(s)-N)//h,185),np.float32)
    for i in range(len(F)): F[i]=np.log(np.abs(rfft(s[i*h:i*h+N]*w))[3:188]+1e-2)
    k=N//h; D=np.abs(F[k:]-F[:-k]).mean(1); p,_=find_peaks(D,height=np.median(D)*1.7,distance=6); t=p*h+N
    np.save(sys.argv[1]+f'/joins{c}.npy',t); print('side',c,'joins',len(t))
    R=lambda L:abs(np.exp(2j*np.pi*t/L).mean())*np.sqrt(len(t))
    for L in (512,1024,1152,2048,4096,8192,16384,32768,65536): print(L,round(R(L),2),end=' | ')
    Ls=np.arange(3500,4700,.5); v=np.array([R(l) for l in Ls]); o=np.argsort(-v)[:4]; print('\nbest 3500-4700:',Ls[o],v[o].round(2),'median',np.median(v).round(2))
    H=np.histogram(t%4096,16,(0,4096))[0]; print('place in 4096:',H); H=np.histogram(t%32768,32,(0,32768))[0]; print('place in 32768:',H)
