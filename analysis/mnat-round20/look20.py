"""look20.py WORK : first look at GEN, 0 to 1,000 s only. Joins (moments at which the wave stops repeating itself) and their distances."""
import sys,numpy as np
from scipy.io import wavfile
r,x=wavfile.read(sys.argv[1]+'/gen.wav'); x=x[:1000*r]
for c in (0,1):
    s=x[:,c].astype(float)
    print('side',c,'rms',round(s.std(),3),'share at the limit',round((np.abs(s)>.98*np.abs(s).max()).mean(),3),'max',round(np.abs(s).max(),3))
m=x.mean(1); d=x[:,0]-x[:,1]; print('sum rms',m.std(),'difference rms',d.std())
for L in range(-400,401,1):
    pass
from numpy.fft import rfft,irfft
n=1<<21; a=rfft(x[:n,0]); b=rfft(x[:n,1]); cc=irfft(a*np.conj(b)); k=np.argmax(np.abs(cc)); print('delay of the sides, samples of 11025:',k if k<n//2 else k-n, cc[k]/np.sqrt((x[:n,0]**2).sum()*(x[:n,1]**2).sum()))
# spectral change every 5 ms
s=x[:,0]; h=55; N=1024; w=np.hanning(N)
F=np.array([np.log(np.abs(rfft(s[i:i+N]*w))[5:190]+1e-3) for i in range(0,len(s)-N,h)])
D=np.abs(F[12:]-F[:-12]).mean(1); np.save(sys.argv[1]+'/D.npy',D)
from scipy.signal import find_peaks
p,_=find_peaks(D,height=np.median(D)*1.5,distance=8); t=p*h/r; g=np.diff(t); print('joins',len(p)); print('distances, percentiles 5..95',np.percentile(g,[5,25,50,75,95]).round(3))
H,e=np.histogram(g,np.arange(0,2,.02)); print(' '.join(map(str,H)))
z=np.zeros(len(D)); z[p]=1; A=np.abs(rfft(z-z.mean()))**2; f=np.arange(len(A))/(len(D)*h/r); o=np.argsort(-A[(f>.2)&(f<20)])[:10]; ff=f[(f>.2)&(f<20)]; print('beat of the joins, Hz',ff[o].round(4),(A[(f>.2)&(f<20)][o]/np.median(A)).round(1))
