# per.py: needs g.i16. How often the waveform repeats (autocorrelation, peaks in samples at 44100 a second).
import numpy as np
x=np.memmap("g.i16","<i2","r")
for t0 in (195,1151,6000,10076,14021,17000):
    s=x[int(t0*44100):int((t0+3)*44100)]/64.; s=s-s.mean(); N=1<<19
    d=np.diff(s); ac=np.fft.irfft(np.abs(np.fft.rfft(d,N))**2)[:9000]; ac/=ac[0]
    pk=[i for i in range(30,8990) if ac[i]==ac[i-25:i+26].max()]
    print(t0,[(i,round(float(ac[i]),2)) for i in sorted(pk,key=lambda i:-ac[i])[:10]])
