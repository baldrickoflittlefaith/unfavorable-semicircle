"""3a: steady thin lines from 2 to 450 Hz, whole soundtrack and inside the repeated passages. python hum.py WORK > hum.txt
Spectra of 60 s pieces (0.017 Hz apart, Hann); each evened out by its own median within 1 Hz; middle value over the pieces. A steady line stands over 6 dB in the middle piece."""
import sys,numpy as np; from scipy.ndimage import median_filter
x=np.fromfile(sys.argv[1]+"/h1.f32",np.float32); n=60000; w=np.hanning(n); f=np.fft.rfftfreq(n,1e-3); k=(f>=1)&(f<=450)
def sp(ts):
    A=[]
    for t in ts:
        y=x[int(t*1000):int(t*1000)+n]
        if y.std()<100: continue
        P=np.abs(np.fft.rfft(y*w))[k]**2; A.append(10*np.log10(P/median_filter(P,121)))
    return np.median(A,0),len(A)
F=f[k]
for nm,ts in (("whole soundtrack",np.arange(0,34900,60)),("0:00 to 3:20",np.arange(0,12000,60)),("3:26 to 6:06",np.arange(12400,21900,60)),("6:06 to the end",np.arange(22000,34000,60))):
    v,m=sp(ts); i=[j for j in np.argsort(-v)[:400] if v[j]==v[max(0,j-6):j+7].max()][:12]; print("%s, %d pieces, usual spread %.1f dB:"%(nm,m,v.std()),"; ".join("%.3f Hz %+.1f dB"%(F[j],v[j]) for j in i))
    for k0 in (8.82,4.41,9.6,2.205,1.6): print("   a sample rate of %g/s would put 50 and 60 Hz at"%(5000*k0),", ".join("%.2f Hz %+.1f dB"%(h/k0,v[abs(F-h/k0)<.04].max()) for h in (50,60,100,120)))
