"""Step 2. python -B clock.py WORK NAME RATE START [START ...] : do the jumps between the heights fall on a grid?  Pieces of at most 60 s, one at a time; run under ulimit -v 6000000."""
import sys,numpy as np
from scipy.fft import rfft
from scipy.fft import next_fast_len
import resource
W=sys.argv[1]+"/"; SR=int(sys.argv[3]); X=np.memmap(W+sys.argv[2]+".f32","f4","r"); U=8
def moments(x,top,mid,mi):
    """steep crossings of halfway to the upper and to the lower height, in samples"""
    o=[]
    for h in ((top+mid)/2,(mi+mid)/2):
        s=x>h; i=np.nonzero(s[1:]!=s[:-1])[0]; f=(h-x[i])/(x[i+1]-x[i]); st=np.abs(x[i+1]-x[i]); o.append((i+f)[st>.12*(top-mi)/2])
    return np.sort(np.r_[o[0],o[1]])
def spec(t,M): z=np.zeros(M,"f4"); np.add.at(z,np.round(t*U).astype(int)%M,1); return np.abs(rfft(z))/len(t)
for sec in map(float,sys.argv[4:]):
    x=np.array(X[int(sec*SR):int((sec+60)*SR)])
    if len(x)<SR or np.ptp(x)<.005: print("%s from %.0f s: silent or too short"%(sys.argv[2],sec)); continue
    hi=np.median(x[x>np.percentile(x,85)]); lo=np.median(x[x<np.percentile(x,15)]); mid=(hi+lo)/2; t=moments(x,hi,mid,lo)
    if len(t)<200: print("%s from %.0f s: only %d steep crossings"%(sys.argv[2],sec,len(t))); continue
    M=next_fast_len(len(x)*U,real=True); d=SR*U/M; a,b=int(200/d),int((SR-10)/d); rng=np.random.default_rng(1)
    S=spec(t,M); S[:a]=0; S[b:]=0; luck=max(spec(t+rng.uniform(0,.001*SR,len(t)),M)[a:b].max() for _ in range(20))
    print("%s from %.0f s, %.1f s: heights %.3f %.3f %.3f, %d steep crossings; highest of 20 shifted sets %.3f"%(sys.argv[2],sec,len(x)/SR,lo,mid,hi,len(t),luck))
    top=[]
    for _ in range(4): i=int(S.argmax()); top.append("%.4f (%.3f)"%(i*d,S[i])); S[max(0,i-300):i+300]=0
    print("   strongest clocks a second (strength):",", ".join(top),flush=True)
print("   peak memory %d MB"%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024))
