"""First look: best line-up of the whole sound, and wandering of the best delay. Usage: look.py WORK"""
import numpy as np, sys
from scipy.signal import butter, sosfiltfilt, correlate
z=np.load(sys.argv[1]+'/cuts.npz'); FS=44100; rng=np.random.default_rng(1)
def bp(x,lo,hi): return sosfiltfilt(butter(4,[lo,hi],'band',fs=FS,output='sos'),x)
def xc(p,q,M):
    c=correlate(q,p,'full'); m=len(p)-1; c=c[m-M:m+M+1]/np.sqrt((p**2).sum()*(q**2).sum()); k=np.abs(c).argmax(); return k-M,c[k]
B=[(40,4000),(40,90),(90,200),(200,400),(400,800),(800,1600),(1600,3200)]
for i in range(6):
    for n in 'bm':
        if f'{n}{i}' not in z: continue
        a=z[f'a{i}'][:,0]; b=z[f'{n}{i}'][:,0]
        print(f'sound {i+1}, copy 1 against', {'b':'copy 2','m':'copy 1 in the MP4'}[n])
        for lo,hi in B:
            p,q=bp(a,lo,hi),bp(b,lo,hi); k,c=xc(p,q,6000); lev=10*np.log10((q**2).sum()/(p**2).sum())
            print(f'   {lo}-{hi} Hz: best delay {k:6d} samples, match {c:+.3f}, level {lev:+.2f} dB, wrong places',end=' ')
            print(' '.join('%.3f'%abs(xc(p,np.roll(q,s),6000)[1]) for s in (88200,176400,264600)))
