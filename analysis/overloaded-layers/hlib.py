"""The three rules of CHECKS.txt, step 1.  H: heights at rest.  S: sizes of the runs.  T: heights read at a clock."""
import numpy as np
from scipy.signal import resample_poly
SR=44100
def levels(v,kmax=5,bins=240):
    """best split of the values into k heights, k=1..kmax; -> {k:(within share, heights, shares)}"""
    lo,hi=v.min(),v.max(); h,e=np.histogram(v,bins,(lo,hi+1e-9)); c=(e[1:]+e[:-1])/2; h=h.astype(float)
    W=np.r_[0,np.cumsum(h)]; M=np.r_[0,np.cumsum(h*c)]; Q=np.r_[0,np.cumsum(h*c*c)]; i,j=np.meshgrid(np.arange(bins+1),np.arange(bins+1),indexing="ij")
    with np.errstate(all="ignore"): w=W[j]-W[i]; C=np.where((j>i)&(w>0),Q[j]-Q[i]-(M[j]-M[i])**2/w,0); C=np.where(j<i,np.inf,np.maximum(C,0))
    tot=C[0,-1]+1e-12; D=C[0].copy(); back=[]; o={}
    for k in range(1,kmax+1):
        if k>1: A=D[:,None]+C; b=A.argmin(0); D=A[b,np.arange(bins+1)]; back.append(b)
        cut=[bins]
        for b in back[::-1]: cut.append(int(b[cut[-1]]))
        cut=sorted(set(cut+[0])); g=[(a,b) for a,b in zip(cut,cut[1:]) if W[b]>W[a]]; o[k]=(D[-1]/tot,np.array([(M[b]-M[a])/(W[b]-W[a]) for a,b in g]),np.array([(W[b]-W[a])/W[-1] for a,b in g]))
    return o
def few(v,allv,near=.6):
    """smallest k that passes: (k, heights, shares, within, share of all values near a height) or k=0"""
    if len(v)<200: return 0,[],[],1,0
    L=levels(v)
    for k in (2,3,4,5):
        w,m,s=L[k]
        if len(m)==k and w<=.25/k**2 and s.min()>=.05:
            sp=np.diff(m).min(); n=np.mean(np.abs(allv[:,None]-m[None]).min(1)<.15*sp)
            if n>=near: return k,m,s,w,n
    return 0,[],[],L[2][0],0
def rng(x): a,b=np.percentile(x,(.5,99.5)); return b-a
def H(x):
    R=rng(x); w=np.lib.stride_tricks.sliding_window_view(x,5); rest=(w.max(1)-w.min(1))<.08*R; return few(x[2:-2][rest],x[::3])
def runs(x,R):
    """sizes of the runs from turn to turn, turns under 0.05 R ignored"""
    d=np.diff(x); t=np.r_[0,np.nonzero(d[1:]*d[:-1]<=0)[0]+1,len(x)-1]; y=x[t].tolist(); p=[y[0]]; dr=0; th=.05*R
    for v in y[1:]:
        if dr==0:
            if abs(v-p[0])>th: dr=1 if v>p[0] else -1; p.append(v)
        elif (v-p[-1])*dr>0: p[-1]=v
        elif abs(v-p[-1])>th: p.append(v); dr=-dr
    return np.abs(np.diff(p))
def Srule(x):
    R=rng(x); r=runs(x,R); r=r[r>.15*R]
    if len(r)<20: return 0,[],0
    g=np.geomspace(r.min(),r.max(),60); a=np.array([np.abs(r/q-1)<.12 for q in g]); n=a.mean(1); i=int(n.argmax())
    if n[i]>=.8: return 1,[g[i]/R],n[i]
    b=(a[:,None]|a[None]).mean(2); i,j=np.unravel_index(b.argmax(),b.shape); return (2,sorted([g[i]/R,g[j]/R]),b.max()) if b.max()>=.8 else (0,sorted([g[i]/R,g[j]/R]),b.max())
def lines(y,fs,lo=500,hi=44100,n=12):
    out=[]
    for z in (y**4,np.diff(y,append=y[-1])**2):
        P=np.abs(np.fft.rfft((z-z.mean())*np.hanning(len(z))))**2; f=np.fft.rfftfreq(len(z),1/fs); a,b=np.searchsorted(f,(lo,hi)); m=np.array([np.median(P[q:q+300]) for q in range(0,len(P),300)]); q=P/np.repeat(m,300)[:len(P)]; q=q[a:b]
        for _ in range(n//2):
            i=int(q.argmax()); s=q[i]; j=i+a; d=(np.log(P[j+1]+1e-30)-np.log(P[j-1]+1e-30))/2/(2*np.log(P[j]+1e-30)-np.log(P[j-1]+1e-30)-np.log(P[j+1]+1e-30)+1e-30); out.append((f[j]+np.clip(d,-.5,.5)*f[1],s)); q[max(0,i-20):i+20]=0
    return out
def at(y,fs,r,ph):
    n=np.arange(int(len(y)/fs*r)-2); n=n if len(n)<=30000 else np.sort(np.random.default_rng(1).choice(n,30000,False)); t=(n+ph)/r*fs; i=t.astype(int); u=(t-i).astype("f4"); return y[i]*(1-u)+y[i+1]*u
def T(x):
    y=resample_poly(x,4,1).astype("f4"); y=y-np.median(y); y/=rng(y); fs=4*SR; res=(0,[],[],1,0,0,0); luck=0
    for r,s in lines(y,fs):
        if s<25: continue
        for wrong in (0,1):
            best=None
            for ph in np.arange(16)/16:
                v=at(y,fs,r*(1.0137 if wrong else 1),ph); q=few(v,v)
                if q[0] and (best is None or q[4]>best[4]): best=q
            if best and wrong: luck=max(luck,best[0])
            if best and not wrong and best[4]>res[4]: res=(*best,r,s)
    return res,luck
