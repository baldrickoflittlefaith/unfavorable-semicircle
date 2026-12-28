"""Test on the first tone recording, and where both recordings start in the layer. Run in WORK."""
import numpy as np; from scipy.signal import resample_poly; from numpy.fft import rfft,irfft
r=np.load("read.npy").astype(float)
def truth(k): z=np.load(__import__("os").environ["HM"]+"/avg_%s.npz"%k); s=z["avg"].astype(float); n=z["n"]; e=np.flatnonzero(n>0)[-1]+1; return resample_poly(np.nan_to_num(s[:e]),5,1)
def loc(k,L=2*44100,name=""):
    s=truth(k); m=1<<25; R=rfft(r-r.mean(),m); c=np.cumsum(np.r_[0,(r-r.mean())**2]); 
    for i in range(0,len(s)-L,L*4):
        p=s[i:i+L]-s[i:i+L].mean(); x=irfft(R*np.conj(rfft(p,m)),m)[:len(r)-L]/np.sqrt(np.maximum(c[L:len(r)]-c[:len(r)-L],1))/np.linalg.norm(p); b=irfft(R*np.conj(rfft(p[::-1],m)),m)[:len(r)-L]/np.sqrt(np.maximum(c[L:len(r)]-c[:len(r)-L],1))/np.linalg.norm(p); j=np.abs(x).argmax(); print(k,"piece %.0f s"%(i/44100),"best %+.3f at layer value %d, start of recording %d | backwards %.3f"%(x[j],j,j-i,np.abs(b).max()),flush=True)
loc("early"); loc("late")
s=truth("early"); L=882000; v=[]
for i in range(8): a=i*L+44100; x=r[a-29469:a-29469+L]; v.append((np.corrcoef(x,s[a:a+L])[0,1],np.corrcoef(x,s[a+44100:a+44100+L])[0,1]))
print("first recording, never taught, 20 s blocks: r / moved 1 s:"," ".join("%.3f/%.3f"%q for q in v),"| middle block %.3f"%np.median([q[0] for q in v]))
