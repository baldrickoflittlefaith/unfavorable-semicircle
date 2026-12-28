"""Does the wave go on across RELOCK's silences as if no time had passed (d = 0) or as if the silence had passed (d = its length)?  Rules: CHECKS.txt, step 1.
python -B across.py controls WORK RELOCK.webm   makes and tests the ten controls;   python -B across.py relock WORK RELOCK.webm"""
import sys,os,glob,subprocess,numpy as np
from edges import *
M,ST,SK=12,8,6; D=np.arange(-40,281); S0,E0=138.99,259.48; G=E0-S0
off=SK+ST*np.arange(M)                         # distance of the values from the edge
Jb=(off[:,None]+off[None])                     # lag between a before-value and an after-value, plus d
def states(x):
    """silent (True) or sounding, for the stretch from the end of cut k to the start of cut k+1"""
    K=int(len(x)/P)-1; a=np.round(E0+np.arange(K)*P+15).astype(int); w=np.arange(570); c=np.r_[np.zeros((1,x.shape[1])),np.cumsum(x.astype(float)**2,0)]
    return np.sqrt(((c[a+570]-c[a])/570)).max(1)<.01
def acov(x,ks):
    """likeness inside the sounding pieces, by lag, unbiased; pieces are 602 samples, minus the edges"""
    n=590; a=np.round(E0+ks*P+6).astype(int); y=x[a[:,None]+np.arange(n)].astype(float); F=np.abs(np.fft.rfft(y,2048,axis=1))**2; r=np.fft.irfft(F.sum(0))[:n]/(np.arange(n,0,-1)*len(ks)); return r
def psd(r,L=480):
    """a proper likeness function up to lag L: taper, negative power set to 0"""
    w=np.r_[np.ones(L-60),.5+.5*np.cos(np.pi*np.arange(60)/60)]; q=r[:L]*w; q=np.r_[q,np.zeros(4096-2*L+1),q[1:][::-1]]; f=np.fft.rfft(q).real; f=np.maximum(f,f.max()*1e-6); return np.fft.irfft(f)[:2048]
T0=np.abs(off[:,None]-off[None])
def score(x,s,e,r):
    """cuts with last sample before s and first after e (rounded): log chance of the after-values for each d, less that with no link.  cuts x d"""
    r=r/r[0]; C=r[T0]+1e-3*np.eye(M); L=np.linalg.cholesky(C); Ci=np.linalg.inv(C); ld=2*np.log(np.diag(L)).sum()
    b=x[(s[:,None]-off)]; a=x[(e[:,None]+off)]; v=np.sqrt((b**2).mean(1)+(a**2).mean(1))/2**.5; ok=v>1e-3; b=b[ok]/v[ok,None]; a=a[ok]/v[ok,None]
    n0=-.5*(np.einsum("ni,ij,nj->n",a,Ci,a)+ld); o=np.empty((len(b),len(D)),"f4")
    for i,d in enumerate(D):
        X=r[np.abs(Jb+d)]; W=X.T@Ci; V=C-W@X; V=(V+V.T)/2; w,U=np.linalg.eigh(V); w=np.maximum(w,1e-3); z=(a-b@W.T)@U; o[:,i]=-.5*((z*z/w).sum(1)+np.log(w).sum())-n0
    return o,ok
def centre(x,ks):
    """middle frequency (Hz) of the pieces"""
    n=590; a=np.round(E0+ks*P+6).astype(int); F=np.abs(np.fft.rfft(x[a[:,None]+np.arange(n)]*np.hanning(n),axis=1))**2; F[:,0]=0; return (F*np.arange(F.shape[1])).sum(1)/F.sum(1)*SR/n
def cuts(x,dead,k0,k1,kind="cut"):
    """cut k lies between stretches k-1 and k; returns (index of last before-stretch, first after-stretch)"""
    k=np.arange(max(k0,2),min(k1,len(dead)-2))
    if kind=="cut": k=k[~dead[k-1]&~dead[k]]; return k-1,k
def one(x,dead,k0,k1,ret=False):
    """all plain cuts of a stretch, in pieces of 10 s -> scores by d, summed for each piece"""
    O=[];LL=[]
    for a in range(k0,k1,610):
        b=min(a+610,k1); ks=np.arange(max(a,1),min(b,len(dead)-1)); ks=ks[~dead[ks]]
        if len(ks)<100: continue
        r=psd(acov(x,ks)); p,q=cuts(x,dead,a,b); s=np.floor(S0+q*P-1e-6).astype(int); e=np.ceil(E0+q*P).astype(int); o,ok=score(x,s,e,r); O.append(o.sum(0)); 
        if ret:
            v=np.sqrt((x[s[ok][:,None]-off]**2).mean(1)); f=centre(x,p[ok]); LL.append((o,v,f,q[ok]))
    return (np.array(O),LL) if ret else np.array(O)
def say(nm,O):
    t=O.sum(0); g=int(round(G)); i0=np.flatnonzero(D==0)[0]; w=lambda c:t[(D>=c-3)&(D<=c+3)].max(); n=lambda c:O[:,(D>=c-3)&(D<=c+3)].max(1)
    print("%-26s best d %4d (%8.0f)  near 0: %8.0f  near %d: %8.0f  pieces for 0: %3d, for %d: %3d of %3d ; pieces above no link: %d"%(nm,D[t.argmax()],t.max(),w(0),g,w(g),(n(0)>n(g)).sum(),g,(n(g)>n(0)).sum(),len(O),(O.max(1)>0).sum()),flush=True)
def make(src,ss,dead,mode,out,gate=None):
    """RELOCK's own silences (first 150 s after 900 s) put into another sound, then MP3 and Vorbis"""
    N=150*SR; y=load(src,ss,260)[:,0].copy(); y*=.15/np.sqrt((y**2).mean()); ph=np.arange(N)/P; k=np.floor((np.arange(N)-E0)/P).astype(int); fr=(np.arange(N)-E0)-k*P; on=(fr<P-G); d=dead[np.clip(k+K0,0,None)]; on&=~d
    if mode=="replaced": z=y[:N]*on
    else:            # time stands still while it is silent
        z=np.zeros(N,"f4"); z[on]=y[:on.sum()]
    z=np.clip(z,-1,1); z=np.stack([z,z],1).astype("<f4").tobytes()
    p1=subprocess.run(["ffmpeg","-v","error","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-c:a","libmp3lame","-b:a","128k","-f","mp3",out+".mp3","-y"],input=z,check=True); subprocess.run(["ffmpeg","-v","error","-i",out+".mp3","-c:a","libvorbis","-q:a","4","-y",out+".ogg"],check=True)
K0=int(900*61)
if __name__=="__main__":
    mode,W,f=sys.argv[1:4]; R=load(f); dead=states(R); print("silent stretches",dead.sum(),"of",len(dead))
    if mode=="controls":
        F="one-offs/first-channel/"; T="one-offs/second-channel/"; src=[("LOCK",glob.glob(F+"*LOCK-P5*")[0],300),("DELOCK",glob.glob(F+"*DELOCK*")[0],5),("RETIO",glob.glob(T+"RETIO*")[0],20),("HOLDOUT",T+"HOLDOUT.webm",1200),("HARVEST",glob.glob(T+"*HARVEST*")[0],3000)]
        for nm,s,ss in src:
            for m in ("inserted","replaced"):
                o=W+"/%s-%s"%(nm,m); make(s,ss,dead,m,o); y=load(o+".ogg")[:,:1]
                h=np.abs(edges(profile(y[:,0],0,150*61))[0]-S0)   # codecs may add a delay
                say(nm+" "+m+" (edge moved %.1f)"%h,one(y[:,0],dead[K0:K0+150*61],0,149*61))
    else:
        for c in (0,1):
            A=[]
            for a in range(0,1650,150):
                O,L=one(R[:,c],dead,a*61,min((a+150)*61,len(dead)-1),True); say("side %d from %d s"%(c,a),O); A+=[(O,L)]
            O=np.concatenate([a[0] for a in A]); say("side %d all"%c,O); o=np.concatenate([l[0] for a in A for l in a[1]]); v=np.concatenate([l[1] for a in A for l in a[1]]); fr=np.concatenate([l[2] for a in A for l in a[1]]); q=np.concatenate([l[3] for a in A for l in a[1]]); m=(v>np.median(v))&(fr<300); print("cuts",len(o),"loud and low",m.sum())
            say("  loud and low",np.array([o[m&(q//610==j)].sum(0) for j in range(166) if (m&(q//610==j)).sum()>20])); np.save(W+"/curve%d.npy"%c,np.array([o.sum(0),o[m].sum(0)]))
