"""chain.py : the way from the bytes to the sound of HOLDOUT, and back. Used by the other programs of this folder.
bytes at 5,000 a second -> joined (band ends at 0.475 of the clock) -> equalizer (real gain, measured) -> cut flat -> short filter (coding) -> average of the copies.
Environment: HOLDOUT_WORK = the folder with letters.npz, bytes.npz, kinds.npz, key.npy (analysis/holdout-file/run.sh); HOLDOUT_OUT = an empty folder for results."""
import os, sys
W = os.environ["HOLDOUT_WORK"].rstrip("/")+"/"; OUT = os.environ["HOLDOUT_OUT"].rstrip("/")+"/"
import numpy as np, scipy.fft as sf
B=np.load(W+"bytes.npz"); D=np.load(W+"letters.npz"); key=np.load(W+"key.npy",allow_pickle=True).item(); I={v:k for k,v in key.items()}; AL="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "
A=D["avg"]; pad=int(D["pad"]); nc=D["n"]; n=34
lab=np.load(W+"kinds.npz")["lab"]; pos=D["pos"]; lab=lab[:len(pos)]; DD=np.diff(pos); ok=np.isfinite(DD); a,c,DD=lab[:-1][ok],lab[1:][ok],DD[ok]; r=np.arange(len(DD)); X=np.zeros((len(DD)+1,2*n)); X[r,a]=1; X[r,n+c]+=1; X[r,n+a]-=1; X[-1,n:]=1
of=np.linalg.lstsq(X,np.r_[DD,0],rcond=None)[0][n:]
L=44106.16; q0=.06
S={g:int(np.floor(AL.index(key[g])*L+q0)) for g in key}; of0=of.copy(); of=np.round(of-.32)
wrap=lambda x,p:(x+p/2)%p-p/2
V=5320*50; NS=5320*441; OFF=2*V//V*0
c0=1.863; M=5320; NV=265200
def forward(v,resp,c=c0):
    U=sf.fft(v,V,workers=2); k=np.arange(NS//2+1); X=np.zeros(NS//2+1,complex); m=V//2; X[:m]=U[:m]*resp[:m]*np.exp(-2j*np.pi*k[:m]/NS*c); return sf.irfft(X,NS,workers=2)*NS/V
def adjoint(y,resp,c=c0):
    k=np.arange(V//2); Y=sf.rfft(y,NS,workers=2)[:V//2]*resp[:V//2]*np.exp(2j*np.pi*k/NS*c); return sf.irfft(np.r_[Y,0],V,workers=2)
# target sound, sample s of the long sound; letters laid in place (circular length NS; needs 53*44106=2,337,618 < NS)
y=np.zeros(NS); w=np.zeros(NS)
for g in key:
    o=int(np.round(of[g])); i0=pad-o; ln=44106; y[S[g]+3:S[g]+ln-3]=A[g][i0+3:i0+ln-3]; w[S[g]+3:S[g]+ln-3]=1
Q0=lambda M: np.arange(25*M)/(50*M)
CL=.955
def nextM(x):
    while True:
        k=x
        for p in (2,3,5,7):
            while k%p==0: k//=p
        if k==1: return x
        x+=1
class Run:
    def __init__(s,cs,y=y,w=w,tail=300):
        s.cs=cs; s.g=[I[c] for c in cs]; a=S[s.g[0]]; b=S[s.g[-1]]+44106; s.j0=int(np.ceil((a-c0)/8.82))-tail; s.j0-=s.j0%4; j1=int((b-c0)/8.82)+tail; s.M=nextM(int(np.ceil((j1-s.j0)/50))+1); s.N=50*s.M; s.NO=441*s.M; s.s0=int(np.floor(c0+8.82*s.j0)); s.c=c0+8.82*s.j0-s.s0
        idx=np.arange(s.s0,s.s0+s.NO); ok=(idx>=a)&(idx<b); s.y=np.zeros(s.NO); s.w=np.zeros(s.NO); s.sig=np.ones(s.NO); s.y[ok]=y[idx[ok]]; s.w[ok]=w[idx[ok]]
        for g in s.g: q=(idx>=S[g])&(idx<S[g]+44106); s.sig[q]=np.sqrt(.004**2+.0075/nc[g])
        s.k=np.arange(s.N//2); s.e=np.exp(-2j*np.pi*s.k/s.NO*s.c); s.ph=(s.j0+np.arange(s.N))%4; s.j=s.j0+np.arange(s.N); s.let=np.full(s.N,-1)
        for g in s.g: s.let[(s.j>=(S[g]-c0)/8.82)&(s.j<(S[g]+44106-c0)/8.82)]=g
        s.q=s.k/s.N
    def f(s,v,R): X=np.zeros(s.NO//2+1,complex); X[:s.N//2]=sf.fft(v)[:s.N//2]*R*s.e; return sf.irfft(X,s.NO)*s.NO/s.N
    def ft(s,z,R): Y=sf.rfft(z)[:s.N//2]*R*s.e.conj(); return sf.irfft(np.r_[Y,0],s.N)*s.sc
    def init(s,R):
        r=np.random.default_rng(0); a=r.normal(size=s.N); b=r.normal(size=s.NO); s.sc=1.; s.sc=(s.f(a,R)@b)/(a@s.ft(b,R))
    def solve(s,v,R,priorf,dc=0.,outer=8,it=150,floor=0.,box=True,verbose=False):
        s.init(R); W2=s.w/(s.sig**2+floor**2)
        for o in range(outer):
            mu,sd=priorf(s,v); f=s.f(v,R)+dc; un=abs(s.y)<.9; m=(un|((s.y>=.9)&(f<CL))|((s.y<=-.9)&(f>-CL)))*W2; t=np.where(un,s.y,np.sign(s.y)*CL)-dc
            hi=127/128
            pen=(0 if not box else 1); out=(v>hi)|(v<-1); P=np.where(out&(pen==1),1/.004**2,0.); T=np.clip(v,-1,hi)
            D=1/np.sqrt(1/sd**2+P); b=D*(s.ft(m*t,R)+mu/sd**2+P*T); x=v/D; A=lambda x: D*(s.ft(m*s.f(D*x,R),R))+D*D*(1/sd**2+P)*x
            r=b-A(x); p=r.copy(); rs=r@r; r0=b@b
            for i in range(it):
                Ap=A(p); a=rs/(p@Ap); x=x+a*p; r=r-a*Ap; rn=r@r
                if rn<1e-14*r0: break
                p=r+rn/rs*p; rs=rn
            v=D*x
            if verbose: print(o,i,s.miss(v,R,dc),flush=True)
        return v
    def miss(s,v,R,dc=0.):
        f=s.f(v,R)+dc; o={}
        for g in s.g: a=S[g]-s.s0; z=slice(a+100,a+44000); u=abs(s.y[z])<.9; e=np.where(u,s.y[z]-f[z],np.where(s.y[z]>0,np.minimum(f[z]-CL,0),np.maximum(f[z]+CL,0))); o[key[g]]=round(1e3*float(np.sqrt(np.mean(e**2))),1)
        return o
def getv(r,v0): return v0[r.j]
def pr(q3=True,q1=False,sl=2.9,sloud=.7,shi=.05):
    def p(s,v):
        mu=np.zeros(s.N); sd=np.full(s.N,sloud)
        for q,on in ((3,q3),(1,q1)):
            if on: lo=np.flatnonzero(s.ph[:-1]==q); h=lo+1; t=v[lo]+v[h]>0; mu[lo]=np.where(t,(253.4-128)/128,(2.3-128)/128); sd[lo]=sl*.7/128; mu[h]=np.where(t,127/128,-1.); sd[h]=shi/128
        return mu,sd
    return p
LAG=40
def post(f,h): # h symmetric? general taps -LAG..LAG
    n=nextM(len(f)+200); return sf.irfft(sf.rfft(f,n)*sf.rfft(np.r_[h[LAG:],np.zeros(n-2*LAG-1),h[:LAG]]),n)[:len(f)]
def calib(vl,Rn,nodes,k,h,C,rounds=4,ww=None,upd=True,verbose=True,mask=None):
    """vl: values per run; alternates gauss-newton for gain nodes and post filter"""
    nn=len(nodes)
    for it in range(rounds):
        # post filter + clip level
        XX=0;XY=0
        for c,r in Rn.items():
            f=np.clip(r.f(vl[c],np.interp(r.q,nodes,k,right=0)),-C,C)
            for g in r.g:
                a=S[g]-r.s0; z=np.arange(a+2300,a+41800); X=np.array([f[z]]+[f[z-l]+f[z+l] for l in range(1,LAG+1)]).T; X=np.c_[X,np.ones(len(z))]; q=ww[c]; XX=XX+q*X.T@X; XY=XY+q*X.T@r.y[z]
        hh=np.linalg.solve(XX+1e-7*np.eye(LAG+2)*XX[0,0],XY); h=np.r_[hh[1:LAG+1][::-1],hh[:LAG+1]]; dc=hh[-1]
        XX=0;XY=0;out=[]
        for c,r in Rn.items():
            R=np.interp(r.q,nodes,k,right=0); f0=r.f(vl[c],R); m=(abs(f0)<C)*1.; e=r.y-post(np.clip(f0,-C,C),h)-dc
            for g in r.g:
                a=S[g]-r.s0; z=slice(a+2300,a+41800); out.append((key[g],round(1e3*float(np.std(e[z])),1)))
            U=sf.fft(vl[c])[:r.N//2]*r.e; J=[]
            for j in range(nn):
                o=np.zeros(nn); o[j]=1; X=np.zeros(r.NO//2+1,complex); X[:r.N//2]=U*np.interp(r.q,nodes,o,right=0); J.append(post(m*sf.irfft(X,r.NO)*r.NO/r.N,h))
            J=np.array(J)
            for g in r.g: a=S[g]-r.s0; z=slice(a+2300,a+41800); XX=XX+ww[c]*J[:,z]@J[:,z].T; XY=XY+ww[c]*J[:,z]@e[z]
        dk=np.linalg.solve(XX+1e-6*np.eye(nn)*np.trace(XX)/nn,XY)
        if upd: k=k+dk
        if verbose: print(it,"C",C,out,"dk",round(float(np.abs(dk).max()),3),flush=True)
    return k,h,dc,out
def solve2(r,v,R,h,dc,C,priorf,outer=6,it=150,step=1.,verbose=False,box=True,W2=None):
    r.init(R); hr=h[::-1]; W2=r.w/r.sig**2 if W2 is None else W2; nn=len(r.y)
    for o in range(outer):
        mu,sd=priorf(r,v); f=r.f(v,R); m=(abs(f)<C)*1.; e=r.y-post(np.clip(f,-C,C),h)-dc
        P=np.where((v>127/128)|(v<-1),1/.01**2,0.) if box else np.zeros(r.N); T=np.clip(v,-1,127/128)
        D=1/np.sqrt(1/sd**2+P); b=D*(r.ft(m*post(W2*e,hr),R)+(mu-v)/sd**2+P*(T-v)); x=np.zeros(r.N)
        A=lambda x: D*r.ft(m*post(W2*post(m*r.f(D*x,R),h),hr),R)+x
        q=b.copy(); p=q.copy(); rs=q@q; r0=rs
        for i in range(it):
            Ap=A(p); a=rs/(p@Ap); x=x+a*p; q=q-a*Ap; rn=q@q
            if rn<1e-10*r0: break
            p=q+rn/rs*p; rs=rn
        v=v+step*D*x
        if verbose: print("  ",o,i,miss2(r,v,R,h,dc,C),flush=True)
    return v
def miss2(r,v,R,h,dc,C):
    e=r.y-post(np.clip(r.f(v,R),-C,C),h)-dc; o={}
    for g in r.g: a=S[g]-r.s0; o[key[g]]=round(1e3*float(np.sqrt(np.mean(e[a+200:a+43900]**2))),1)
    return o
FK=np.array([0,.5,1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,6.5,7,8,9,10,11,12,13,14,15,16,17,22.05]); MS=np.array([3,3.5,2.6,3.2,2.9,1.9,2.9,2.8,1.7,2.5,1.7,1.2,1.15,.7,.85,.9,.9,1,.8,.65,.65,.45,.4,.3,.3,.3])*1e-3
def specW(r,scale=1.):
    """inverse noise power by frequency (amplitude density scaled to white-equivalent rms)"""
    f=np.arange(r.NO//2+1)/r.NO*44.1; s=np.interp(f,FK,MS)*np.sqrt(22.05/.5); s=np.sqrt(s**2+scale**2); return 1/s**2
def solve3(r,v,R,h,dc,C,priorf,outer=6,it=200,verbose=False,box=True,extra=None):
    r.init(R); hr=h[::-1]
    nz=np.sqrt(.0075/min(nc[g] for g in r.g)); SW=specW(r,nz); ws=r.w; WW=lambda e: ws*sf.irfft(sf.rfft(ws*e)*SW,r.NO)
    for o in range(outer):
        mu,sd=priorf(r,v); f=r.f(v,R); m=(abs(f)<C)*1.; e=r.y-post(np.clip(f,-C,C),h)-dc
        P=np.where((v>127/128)|(v<-1),1/.02**2,0.) if box else np.zeros(r.N); T=np.clip(v,-1,127/128)
        D=1/np.sqrt(1/sd**2+P); b=D*(r.ft(m*post(WW(e),hr),R)+(mu-v)/sd**2+P*(T-v)); x=np.zeros(r.N)
        A=lambda x: D*r.ft(m*post(WW(post(m*r.f(D*x,R),h)),hr),R)+x
        q=b.copy(); p=q.copy(); rs=q@q; r0=rs
        for i in range(it):
            Ap=A(p); a=rs/(p@Ap); x=x+a*p; q=q-a*Ap; rn=q@q
            if rn<1e-8*r0: break
            p=q+rn/rs*p; rs=rn
        # damp: keep best of steps
        best=None
        for st in (1.,.6,.3,.1):
            vv=v+st*D*x; ee=r.y-post(np.clip(r.f(vv,R),-C,C),h)-dc; c=ee@WW(ee)+np.sum((vv-mu)**2/sd**2)+np.sum((np.clip(vv,-1,127/128)-vv)**2)/.02**2*box
            if best is None or c<best[0]: best=(c,vv,st)
        v=best[1]
        if verbose: print("  ",o,i,best[2],round(best[0]),miss2(r,v,R,h,dc,C),flush=True)
    return v
def decode(r,k,nodes,h,dc,C,q1,q3,stages=((8,150),(4,300),(4,500)),v=None,verbose=False):
    R=np.interp(r.q,nodes,k,right=0)
    if v is None: v=np.zeros(r.N)
    v=solve3(r,v,R,h,dc,C,pr(False,False,sloud=.7),stages[0][0],stages[0][1],verbose=verbose)
    for a,b in stages[1:]:
        for t in range(2): v=solve3(r,v,R,h,dc,C,pr(q3,q1),a//2,b,verbose=verbose)
    return v,miss2(r,v,R,h,dc,C)
def numbers(r,v,g,ch=1):
    """decoded 16-bit numbers of one channel in letter g: ch 1 (low byte at place 1) or 3"""
    m=r.let==g; lo=np.flatnonzero(m[:-1]&(r.ph[:-1]==ch)); L=v[lo]*128+128; H=v[lo+1]*128+128; H=np.where(H>128,H-256,H); return L,H,r.j[lo]
