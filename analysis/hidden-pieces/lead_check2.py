"""lead_check2.py FILE... : second form, written after lead_check.py was swamped by the blocks of MP3 (576 samples) in WINGSET and gave RETIO only narrowly.
Said beforehand: fold the fast changes of the wave at every length from 1,700 to 2,000 samples in steps of 0.1; compare the folds of the two halves of the sound, both on one clock.
Lengths p for which p/576 or p/1024 (sound coders) is within 0.0004 of a fraction with a denominator up to 16 are left out.
1,853.0 must be the best of all lengths left, in RETIO and in WINGSET, and in no other sound."""
import subprocess,sys,numpy as np
from fractions import Fraction
from scipy.ndimage import uniform_filter1d
SR=44100
def coder(p): return any(abs(p/b-float(Fraction(p/b).limit_denominator(16)))<.0004 for b in (576,1024))
P=np.round(np.arange(1700,2000.05,.1),1); P=np.array([p for p in P if not coder(p)])
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar",str(SR),"-ac","1","-t","1200","-f","f32le","-"],capture_output=True).stdout,"f4").astype("f8")
    d=np.abs(np.diff(x,3)); d=np.minimum(d/(uniform_filter1d(d,2001)+1e-7),8); B=4; d=d[:len(d)//B*B].reshape(-1,B).mean(1); t=np.arange(len(d))*B; h=len(d)//2; r=[]
    for p in P:
        n=int(p//24); k=np.minimum(((t%p)*n/p).astype(int),n-1); g=[np.bincount(k[s],d[s],n)/np.maximum(np.bincount(k[s],minlength=n),1) for s in (slice(0,h),slice(h,None))]; r.append(np.corrcoef(*g)[0,1])
    r=np.array(r); o=np.argsort(-r); i=int(np.flatnonzero(P==1853.0)[0]); far=[j for j in o if abs(P[j]-P[o[0]])>.5][0]
    print("%-32s %5.0f s | best %.1f at %.2f, next %.1f at %.2f | 1,853.0: %.2f, place %d of %d"%(f.split("/")[-1][:32],len(x)/SR,P[o[0]],r[o[0]],P[far],r[far],r[i],int(np.flatnonzero(o==i)[0])+1,len(P)),flush=True)
