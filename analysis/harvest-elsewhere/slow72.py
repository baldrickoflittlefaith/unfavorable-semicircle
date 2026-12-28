"""Are the recordings in HARVEST a second time, slowed about 72 times? python slow72.py > slow72.txt     HARVEST under 55 Hz, sped up."""
from lib import *; from scipy.signal import resample_poly; x=np.memmap(W+"h44.s16",np.int16,"r"); B=360; o=[]
for i in range(0,len(x),44100*600): a=max(0,i-B*200); y=resample_poly(np.asarray(x[a:i+44100*600+B*200],np.float32),1,B); s=(i-a)//B; o.append(y[s:s+(min(len(x),i+44100*600)-i)//B])
h=np.concatenate(o).astype(float); fs=44100/B; print("HARVEST at %.1f points a second, %d points"%(fs,len(h))); REC={k:recording(k) for k in ("long","early","late")}
def even(y): y=irfft(flat(rfft(y),len(y)),len(y)); return env(y,.05*y.std())
PC={k:[(i/R,p[i:i+NP]/np.linalg.norm(p[i:i+NP])) for i in range(0,len(p)-NP+1,NP)] for k,p in ((k,even(resample(v,int(len(v)/8820*R)))) for k,v in REC.items())}
def run(q):
    n=int(len(h)/fs/q*R); y=even(resample(h,n)); m=next_fast_len(n+NP); Y=rfft(y,m); e=np.cumsum(np.r_[0.,y**2]); e=np.sqrt(np.maximum(e[NP:]-e[:-NP],.02*NP)); r={}
    for k,ps in PC.items():
        r[k]=[]; 
        for t,p in ps: s=irfft(Y*rfft(p,m).conj(),m)[:len(e)]/e; b=np.abs(irfft(Y*rfft(p[::-1],m).conj(),m)[:len(e)]/e).max(); i=int(np.abs(s).argmax()); r[k].append((t,float(s[i]),i/R,float(b)))
    return r
def count(v): u=[a[2]-a[0] for a in v]; return max(sum(abs(a-b)<.005 for b in u) for a in u)
res={}; Q=np.arange(70,74.001,.02)
for q in Q: res[q]=run(q)
for k in REC:
    b=max(a[3] for r in res.values() for a in r[k]); q=max(Q,key=lambda q:(sum(abs(a[1]) for a in res[q][k]))); q=max(q+np.arange(-.02,.0201,.004),key=lambda q:sum(abs(a[1]) for a in run(q)[k])); v=run(q)[k]; print("%s: best speed %.3f, %d of %d pieces within 5 ms of one line, middle score %.2f; best backwards at any speed %.2f"%(k,q,count(v),len(v),np.median([abs(a[1]) for a in v]),b))
    if k!="long" or count(v)>4: print("   piece s: score, start of the slowed recording in HARVEST s | "+"; ".join("%.0f: %+.2f, %.0f"%(a[0],a[1],(a[2]-a[0])*q) for a in v))
