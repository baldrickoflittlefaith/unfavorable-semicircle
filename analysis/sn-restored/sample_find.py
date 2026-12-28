"""Step 2b. The averaged sample (parts of 0.3 s and the whole) over all of ⊕BELT, ⊕RATE and ⊕BROTHER at quarter semitones. python -B sample_find.py"""
from lib import *; from sample import lay; import time
y=np.load(W/"sample.npy"); parts=[("whole",0,.9),("0.0",0,.3),("0.2",.2,.3),("0.35",.35,.3),("0.55",.55,.3)]; z=np.load(W/"emph.npz"); em=lambda q:np.interp(q,z["f"],z["e"],right=0)
BE=[0,1,10,12,14,15,16,18,19,20,22,6]; t0=time.time(); Y=shape(y,em); T=[(n,Y[int(a*FS):int((a+l)*FS)]) for n,a,l in parts]; res=[]
NB=16384; TF=[]
for n,t in T:
    for d in (1,-1): w=t[::d]-t.mean(); w=w/np.sqrt(w@w); TF.append((n,d,len(w),sf.rfft(w.astype(np.float32),NB).conj()))
def layall(u):
    "every template, forwards and backwards, over u in blocks"
    LM=max(t[2] for t in TF); hop=NB-LM+1; cs=np.cumsum(np.r_[0,u.astype(float)**2]); med=np.median(u[::7]**2); best={}
    iv={L:(lambda e:np.where(e>.05*L*med,1/np.sqrt(np.maximum(e,1e-12)),0).astype(np.float32))(cs[L:]-cs[:-L]) for L in {t[2] for t in TF}}
    for a in range(0,len(u)-LM,hop*16):
        B=[b for b in range(a,min(a+hop*16,len(u)-LM),hop)]; S=np.zeros((len(B),NB),np.float32)
        for i,b in enumerate(B): v=u[b:b+NB]; S[i,:len(v)]=v
        D=sf.rfft(S,axis=1)
        for n,d,L,F in TF:
            c=sf.irfft(D*F,NB,axis=1)[:,:hop].ravel(); m=iv[L][a:a+len(c)]; c=c[:len(m)]*m; i=int(c.argmax())
            if c[i]>best.get((n,d),(-1,))[0]: best[n,d]=(float(c[i]),a+i)
    return best
def src():
    for k in ["BE0","RATE"]+[f"BE{n}" for n in BE if n]:
        x=decode(path(k),22050)
        for c in (0,1): yield k+"LR"[c],np.array(x[c]),22050,1.132 if k=="RATE" else 1.,(0.,) if k=="RATE" else (0.,.135)
    for k in BRO:
        for c in (0,1): yield str(k)+"LR"[c],np.load(W/f"rest-{k}.npy")[c],FS,1.,(0.,)
for nm,x,fs,base,off in src():
    rows=[]; XX={}; x=x-x.mean()
    for o in off:
        for st in np.arange(-24,24.01,.25):
            sp=2**((st+o)/12)*base                                           # the sample in ⊕BROTHER runs sp times slower than there
            r=FS*sp; top=min(2300*sp,fs/2*.98); N,M,_=lengths(len(x)+1000,r/fs)
            if N not in XX: XX.clear(); XX[N]=sf.rfft(x,N)
            X=XX[N]
            K=min(len(X),M//2+1); G=np.zeros(M//2+1,np.complex64); q=np.arange(K,dtype=np.float32)*np.float32(fs/N); G[:K]=X[:K]*(em(q/sp)*(q<=top)).astype(np.float32); u=sf.irfft(G,M); del G,q
            if len(u)<len(Y)+10: continue
            q=layall(u); rows+=[(n,st+o,q[n,1][0],q[n,1][1]/r,q[n,-1][0]) for n,_ in T]
    del X,XX
    for n,_ in T:
        v=[q for q in rows if q[0]==n]; m=sorted(v,key=lambda q:-q[2])[:3]; res.append((nm,n,m[0][2],max(q[4] for q in v))); print("%-6s %-5s"%(nm,n)," ".join("%.2f at %+.3f st %.2f s;"%(q[2],q[1],q[3]) for q in m),"backwards highest %.2f"%max(q[4] for q in v),flush=True)
    print("   %.0f s"%(time.time()-t0),flush=True)
