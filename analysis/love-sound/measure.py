# The measures A to E in CHECKS.txt.  import, or: python3 -I measure.py WORK SEASON15.pkl > measures.tsv
import sys,os,glob,re,numpy as np
SR=44100
def flat(x,extra=False):
    n=len(x)//441*441; q=x[:n].reshape(-1,441); loud=np.repeat(np.ptp(q,axis=1)>=.01,441); x=x[:n]
    if loud.sum()<4410: return None
    d=x[3:]-x[:-3]; a=np.abs(d); J=np.percentile(a[loud[3:]],98)
    if J<=0: return None
    on=a>J/2; e=np.flatnonzero(np.diff(np.r_[0,on.astype(int),0])); st,en=e[::2],e[1::2]      # runs of large difference
    # an edge: each run; middle of it, jump = largest difference in it
    mid=((st+en-1)//2)+1; jump=np.array([a[s:t].max() for s,t in zip(st,en)]) if len(st) else np.array([])
    sgn=np.array([np.sign(d[s+np.argmax(a[s:t])]) for s,t in zip(st,en)])
    if len(mid)<20: return dict(A=0.,B=9.,edges=len(mid))
    typ=np.median(jump); L=[]; tot=0; runs=[]
    for i,(p,r) in enumerate(zip(mid[:-1],mid[1:])):
        s=x[p+2:r-1]
        if len(s)<4 or len(s)>20*SR: continue
        t=np.arange(len(s))-(len(s)-1)/2; c=(t*s).sum()/(t*t).sum(); res=s-s.mean()-c*t
        k=loud[p:r]
        if res.std()<.15*typ and k.mean()>.5: tot+=r-p; L.append(r-p); runs.append((p,r,s.mean(),res.std()))
    if not L: return dict(A=0.,B=9.,edges=len(mid))
    o=dict(A=tot/loud.sum(),B=(np.percentile(jump,75)-np.percentile(jump,25))/typ,med=np.median(L),p90=np.percentile(L,90),longest=max(L),
      ripple=np.median([r[3] for r in runs])/typ,jump=typ,edges=len(mid))
    if extra: o.update(mid=mid,sgn=sgn,jumps=jump,runs=runs,loud=loud)
    return o
def psd(x,n=4096):
    w=np.hanning(n); m=(len(x)-n)//2048
    p=np.zeros(n//2+1)
    for i in range(m): p+=np.abs(np.fft.rfft(x[i*2048:i*2048+n]*w))**2
    return np.arange(n//2+1)*SR/n,p/m+1e-20
def band(x):
    f,p=psd(x); b=lambda a,c:10*np.log10(p[(f>=a)&(f<c)].mean())
    k=np.convolve(10*np.log10(p),np.ones(9)/9,'same'); fall=[(k[i-20]-k[i+20],f[i]) for i in range(len(f)) if 10000<f[i]<21000 and i+20<len(k)]
    return b(16500,20000)-b(10000,15000),max(fall)
# MP3's own analysis filters, one granule of 576 pitches for every starting place
def window():
    t=open(sys.path[0]+'/window.txt').read().split() if os.path.exists(sys.path[0]+'/window.txt') else open(os.path.dirname(os.path.abspath(__file__))+'/window.txt').read().split()
    h=np.array(t,float); D=np.zeros(512); D[:257]=h
    for i in range(1,256): D[512-i]=-h[i] if i%64 else h[i]
    return D/75038/32
K=np.arange(32)[:,None]; M=np.cos((2*K+1)*(np.arange(64)[None]-16)*np.pi/64)
Tm=np.cos(np.pi/72*(2*np.arange(36)+1+18)[:,None]*(2*np.arange(18)+1)[None])*np.sin(np.pi/36*(np.arange(36)+.5))[:,None]
_i=np.array([-.6,-.535,-.33,-.185,-.095,-.041,-.0142,-.0037]); CS,CA=1/np.sqrt(1+_i*_i),_i/np.sqrt(1+_i*_i)
def bands(x,C,off,slots):                 # 32 bands every 32 samples
    idx=off+32*np.arange(slots)[:,None]+511-np.arange(512)[None]
    return (x[idx]*C).reshape(slots,8,64).sum(1)@M.T
def granules(S,G):                        # then the 36-long cosine transform and the alias step
    S=S[:18*(G+1)].copy(); S[1::2,1::2]*=-1
    X=np.tensordot(S[18*np.arange(G)[:,None]+np.arange(36)[None]],Tm,(1,0))
    for j in range(8):
        u=X[:,:-1,17-j].copy(); d=X[:,1:,j].copy(); X[:,:-1,17-j]=u*CS[j]+d*CA[j]; X[:,1:,j]=d*CS[j]-u*CA[j]
    return X.reshape(G,576)
def grid(x,G=1000,start=None):
    C=window(); x=x.astype(float); G=min(G,len(x)//576-6); st=max(0,(len(x)-(G+6)*576)//2) if start is None else start; st-=st%576
    x=x[st:st+(G+6)*576]; v=np.zeros(576)
    for p in range(32):
        S=bands(x,C,p,18*(G+3))
        for q in range(18): v[p+32*q]=-np.log(np.abs(granules(S[q:],G)[:,96:480])+1e-7).mean()
    u=v-np.array([np.median(np.take(v,range(i-12,i+13),mode='wrap')) for i in range(576)])
    u=(u.reshape(9,64)-np.median(u.reshape(9,64),0)).ravel(); k=int(u.argmax()); far=np.abs((np.arange(576)-k+288)%576-288)>3
    return (u[k]-u[far].mean())/u[far].std(),k,u
if __name__=='__main__':
    import pickle; W,PK=sys.argv[1:3]; todo=[]
    for f in sorted(glob.glob(W+'/*.f32')): todo.append((os.path.basename(f)[:-4],lambda f=f:np.fromfile(f,'f4')))
    d=pickle.load(open(PK,'rb'))
    for k,o in d.items():
        if o['seasons']==[15]: todo.append(('s15_'+k[:8],lambda o=o:o['a'].mean(1)))
    print('sound\tA_flat_share\tB_jump_spread\tmedian_len\tp90_len\tlongest\tripple\tjump\tD_above_16k_dB\tfall_dB\tfall_Hz\tE_z\tE_place')
    part=int(sys.argv[3]) if len(sys.argv)>3 else None      # 0 or 1: do every other sound
    for n,g in (todo if part is None else todo[part::2]):
        x=g(); o=flat(x) or {}; b,(fd,ff)=band(x); z,k=(grid(x)[:2] if not n.endswith(('_clip','_mp3')) else (float('nan'),-1))
        print(n,*(('%.3f'%o[q] if q in o else '-') for q in('A','B','med','p90','longest','ripple','jump')),'%.1f\t%.1f\t%.0f\t%.1f\t%d'%(b,fd,ff,z,k),sep='\t',flush=True)
