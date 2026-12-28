import numpy as np
from scipy.signal import resample_poly
R=8820
def load(f):
    z=np.load(f); return np.array([resample_poly(x.astype(float),1,5) for x in z['S']]),z['gain'],z['priv']
def avg(S,g,p,idx,weighted=True):
    idx=list(idx); w=(g/p**2)[idx] if weighted else np.ones(len(idx)); return (w[:,None]*S[idx]).sum(0)/(w*g[idx]).sum()
N=int(.5*R); H=int(.1*R); NF=4*N; F=np.fft.rfftfreq(NF,1/R)
def stft(x,top=1500):
    w=np.hanning(N); k=F<=top*1.4; P=np.array([np.abs(np.fft.rfft(x[i:i+N]*w,NF))[k]**2 for i in range(0,len(x)-N+1,H)]).T; t=(np.arange(P.shape[1])*H+N/2)/R; return t,F[k],P
def floor(P,f,lo=20,top=1500):
    "median of the spectrum within a third either side"
    out=np.full(P.shape,np.inf); 
    for i in np.flatnonzero((f>=lo)&(f<=top)): a,b=np.searchsorted(f,(f[i]/1.333,f[i]*1.333)); out[i]=np.median(P[a:b],0)
    return out
def tracks(P,f,t,lo=20,top=1500,db=10,mind=.8,gap=2):
    "peaks db over the floor, chained while within one semitone of the chain's running median; up to `gap` frames may be missing"
    Q=10*np.log10(P/floor(P,f,lo,top)+1e-9); live=[]; done=[]
    for j in range(P.shape[1]):
        q=Q[:,j]; k=np.flatnonzero((q[1:-1]>=db)&(P[1:-1,j]>P[:-2,j])&(P[1:-1,j]>=P[2:,j]))+1
        k=[i for i in k if min(abs(f[i]-m) for m in (625,1250))>8]; pk=sorted([(q[i],f[i]) for i in k],reverse=True); used=set()
        for tr in live:
            m=np.median([a[1] for a in tr[-12:]]); c=[(h,v) for h,v in pk if v not in used and abs(12*np.log2(v/m))<=1]
            if c: tr.append((j,c[0][1],c[0][0])); used|={v for h,v in pk if abs(12*np.log2(v/m))<=1}
        for h,v in pk:
            if v not in used: live.append([(j,v,h)]); used|={u for _,u in pk if abs(12*np.log2(u/v))<=1}
        done+=[tr for tr in live if j-tr[-1][0]>gap]; live=[tr for tr in live if j-tr[-1][0]<=gap]
    done+=live; o=[]
    for tr in done:
        a,b=t[tr[0][0]],t[tr[-1][0]]
        if b-a+.1>=mind: v=np.array([x[1] for x in tr]); h=np.array([x[2] for x in tr]); o.append((a,b,float(np.exp((np.log(v)*10**(h/10)).sum()/(10**(h/10)).sum())),float(np.median(h)),len(tr)/(tr[-1][0]-tr[0][0]+1)))
    return sorted(o)
