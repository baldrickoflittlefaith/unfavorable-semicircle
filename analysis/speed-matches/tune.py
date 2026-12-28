import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *; from scipy.signal import resample; import scipy.fft as sf, itertools, time
def cum(x, nb, fps):
    n=4096; f=np.fft.rfftfreq(n,1/FS); hz=250*2**(np.arange(nb+1)*(40/nb)/12); hop=FS/fps/3; m=int((len(x)-n)/hop)+1; i=(np.arange(m)*hop).astype(int); lo=np.searchsorted(f,hz[:-1]);hi=np.maximum(np.searchsorted(f,hz[1:]),lo+1); out=[]
    for a in range(0,m,1024):
        X=np.abs(sf.rfft(np.stack([x[j:j+n] for j in i[a:a+1024]])*np.hanning(n).astype(np.float32),axis=1))**2; c=np.concatenate([np.zeros((len(X),1)),X.cumsum(1)],1); out.append((c[:,hi]-c[:,lo])/(hi-lo))
    return np.concatenate(out)
def feat(x, nb, fps, win=3.0):
    E=cum(x,nb,fps); E=E[:len(E)//3*3].reshape(-1,3,nb).mean(1); Y=np.log(E+1e-9); Y-=uniform_filter1d(Y,int(win*fps)|1,axis=0,mode="nearest"); return np.clip(Y/(Y.std(0)+1e-6),-3,3).astype(np.float32)
def match(q,R,maxs):
    nt=sf.next_fast_len(len(R)+len(q),True); nf=2*q.shape[1]; g=lambda a:sf.rfft2(a,(nt,nf)); nb=q.shape[1]; sh=np.arange(-maxs,maxs+1); inv=lambda A,B:sf.irfft2(A*np.conj(B),(nt,nf))[:len(R)-len(q)+1][:,sh%nf]
    num=inv(g(R),g(q)); er=inv(g(R*R),g(np.ones_like(q))); c=np.r_[0,(q*q).sum(0).cumsum()]; ed=c[np.minimum(nb,nb-sh)]-c[np.maximum(0,-sh)]; return num/np.sqrt(np.maximum(er,1)*ed)*np.sqrt((nb-abs(sh))/nb)
g={i[1]:i for i in items()}; xs={n:read(g[n])[:,0] for n in ("DELOCK","REDLOC","BROTHER 0","⊕BELT 0","RETIO")}; D44=read(g["DELOCK"],0,None,44100)[:,0]
for nb,fps,win,L in [(80,10,3,60),(40,10,3,60),(40,5,3,60),(40,4,3,60),(40,4,3,40),(80,5,3,60),(40,4,6,60),(40,3,4,60)]:
    R={n:feat(x,nb,fps,win) for n,x in xs.items() if n!="DELOCK"}; t0=time.time(); tot=[]
    for st in (45,80,110):
        o=L/1.52; row=[]
        for r in (1.40,1.46,1.49,1.505,1.52,1.535,1.55,1.58,1.64):
            y=resample(D44[int(st*44100):int((st+L/r)*44100)],int(L*FS)).astype(np.float32); q=feat(y,nb,fps,win); s=match(q,R["REDLOC"],24*nb//40); j=np.unravel_index(s.argmax(),s.shape); T=42-20+0; row.append((round(float(s.max()),3),round(j[0]/fps-(st*1.522),1),(j[1]-24*nb//40)*40/nb))
        lk=max(match(q,R[n],24*nb//40).max() for n in R if n!="REDLOC"); tot.append((st,round(float(lk),3),row))
    print(nb,fps,win,L,"time",round(time.time()-t0,1))
    for t in tot: print("   ",t[0],"luck",t[1]," ".join(f"{a}@{b}/{c}" for a,b,c in t[2]))
