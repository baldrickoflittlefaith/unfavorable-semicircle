"""overlap.py > overlap.txt : does STRAND 1 begin with the last seconds of STRAND 0?"""
import numpy as np; from feat import *
FS = 16000; a = seven("STRAND 0")[:, 0].astype(float); b = seven("STRAND 1")[:, 0].astype(float)[:12*FS]; L = FS//4
def ncc(p, x):
    n = len(x)+len(p); r = np.fft.irfft(np.fft.rfft(x, n)*np.conj(np.fft.rfft(p, n)), n)[:len(x)-len(p)+1]; c = np.r_[0, np.cumsum(x**2)]; return r/np.sqrt((p@p)*np.maximum(c[len(p):]-c[:-len(p)], 1e-3*(p@p)))
for d, t in ((1, "forwards"), (-1, "backwards")):
    print(t)
    for s in np.arange(35, 39.2, .25):
        p = a[int(s*FS):int(s*FS)+L][::d]
        if p.std() < 1e-3: continue
        r = ncc(p-p.mean(), b); j = int(r.argmax()); print("  STRAND 0 at %.2f s: best %.3f at %.4f s of STRAND 1, distance %.4f" % (s, r[j], j/FS, s-j/FS))
e = lambda x: np.sqrt((x[:len(x)//1600*1600].reshape(-1, 1600)**2).mean(1)).round(2).tolist()
print("loudness each 0.1 s, STRAND 0 from 37 s:", e(a[37*FS:int(39.8*FS)])); print("STRAND 1 from 0 s:", e(b[:int(2.8*FS)]))
