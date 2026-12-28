"""The read middle at normal speed in HARVEST: 5 s pieces at predicted places. HE=WORK (w/f37feab9.f32, read.npy). python follow.py START..."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","harvest-elsewhere")); from lib import *
h=np.memmap(W+"w/f37feab9.f32",np.float32,"r"); r=np.load(W+"read.npy").astype(float); a0=float(os.environ.get("FROM","174.5")); DUR=float(os.environ.get("LAST","137.5")); n=int(DUR*44100); x=r[int(a0*44100):int(a0*44100)+n]; x=resample(x-x.mean(),int(DUR*R)); y=env(irfft(flat(rfft(x),len(x)),len(x)),1e-3); L=5*R; rng=np.random.default_rng(1)
H=np.zeros(len(h),np.float32); 
for i in range(0,len(h),HOP):
    g=clean(np.pad(np.array(h[max(0,i-R):i+HOP+R]),(0,2*R)))
    if g is not None: s=min(i,R); m=min(HOP,len(h)-i); H[i:i+m]=g[s:s+m]
c=np.cumsum(np.r_[0.,H.astype(float)**2])
def best(p,t,w=20):   # largest |r| within 10 ms of t (samples)
    t=int(t); s=H[t-w:t+w+L].astype(float); q=np.convolve(s,p[::-1],"valid"); e=np.sqrt(np.maximum(c[t-w+L:t+w+L+1]-c[t-w:t+w+1],.02*L)); q=q/e; k=np.abs(q).argmax(); return q[k],(k-w)/2
for st in map(float,sys.argv[1:]):
    print("start %.1f s"%st)
    for k in range(int(DUR//5)):
        p=y[k*L:(k+1)*L]; p=p/np.linalg.norm(p); v,o=best(p,(st+5*k)*R); b,_=best(p[::-1],(st+5*k)*R); z=np.sort([abs(best(p,t)[0]) for t in rng.integers(100,len(H)-L-100,2000)]); print("  %3d s: %+.3f at %+.1f ms, backwards %.3f, random 99%% %.3f most %.3f %s"%(5*k,v,o,abs(b),z[1980],z[-1],"*" if abs(v)>z[1980] else ""))
