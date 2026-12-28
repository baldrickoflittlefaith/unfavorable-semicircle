"""Step 4. python -B search.py WORK LIST OUT.tsv [LONGEST s] : REVI's piece in other soundtracks by loudness in half-tone bands. LIST as analysis/depth-elsewhere/list.tsv (path in column 5)."""
import sys,os,subprocess,time,resource,numpy as np
from scipy.signal import resample_poly
from scipy.fft import rfft,irfft,next_fast_len
W=sys.argv[1]+"/"; ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; WIN,HOP,NB=2048,800,72; LV=((8000,60.,(-36,12)),(1000,7.5,(12,48)),(125,.9375,(48,72)))   # rate, lowest band, half-tones slower
w=np.hanning(WIN).astype("f4")
def bands(x,fs,lo):
    f=np.fft.rfftfreq(WIN,1/fs); b=np.searchsorted(f,lo*2**(np.arange(NB+1)/12)); n=(len(x)-WIN)//HOP+1
    if n<1: return np.zeros((0,NB),"f4")
    s=np.lib.stride_tricks.sliding_window_view(x,WIN)[::HOP]; o=[]
    for a in range(0,n,512): P=np.abs(rfft(s[a:a+512]*w,axis=1))**2; o.append(np.stack([P[:,p:max(q,p+1)].mean(1) for p,q in zip(b,b[1:])],1))
    return np.concatenate(o).astype("f4")
def spectra(path):
    """power in the bands for the three rates, mean of the channels, in blocks"""
    p=subprocess.Popen(["ffmpeg","-v","error","-nostdin","-threads","1","-i",path,"-map","0:a:0","-ac","2","-ar","8000","-f","f32le","-"],stdout=subprocess.PIPE); B=8000*320; out=[[],[],[]]; low=[[],[]]; keep=np.zeros((0,2),"f4")
    while True:
        z=np.frombuffer(p.stdout.read(B*8),"f4"); z=z[:len(z)//2*2].reshape(-1,2)
        if not len(z): break
        y=resample_poly(z,1,8,axis=0).astype("f4"); low[0].append(y); low[1].append(resample_poly(y,1,8,axis=0).astype("f4")); x=np.concatenate([keep,z]); s=sum(bands(x[:,c],8000,60.) for c in (0,1))/2; out[0].append(s); keep=x[len(s)*HOP:]
    p.wait(); r=[np.concatenate(out[0]) if out[0] else np.zeros((0,NB),"f4")]
    for l,(fs,lo,_) in zip(low,LV[1:]): x=np.concatenate(l) if l else np.zeros((0,2),"f4"); r.append(sum(bands(x[:,c],fs,lo) for c in (0,1))/2)
    return r
def logs(P): return np.log(P+1e-5*np.median(P.mean(1)[P.mean(1)>0])+1e-12) if len(P) and P.max()>0 else P*0
def query():
    """REVI's bands on a fine time grid: 0.0125 s, from 60 Hz"""
    a=np.fromfile(W+"aligned.f32","f4").reshape(3,-1)[1:]; x=[resample_poly(v,80,441).astype("f4") for v in a]; f=np.fft.rfftfreq(WIN,1/8000); b=np.searchsorted(f,60*2**(np.arange(NB+1)/12)); S=0
    for v in x: s=np.lib.stride_tricks.sliding_window_view(v,WIN)[::100]; P=np.concatenate([np.abs(rfft(s[i:i+512]*w,axis=1))**2 for i in range(0,len(s),512)]); S=S+np.stack([P[:,p:max(q,p+1)].mean(1) for p,q in zip(b,b[1:])],1)/2
    return logs(S)
def dc(A): A=A-A.mean(1,keepdims=True); return A-A.mean(0)
def scan(S,Q,lv):
    """best mean of two neighbouring pieces in line: rows (half-tones slower, backwards, score, frame)"""
    fs,lo,(h0,h1)=LV[lv]; T=len(S); M=next_fast_len(T+16,real=True); o=[]; dt=HOP/fs; F={}
    base=round(12*np.log2(60/lo))
    for h in range(h0,h1+(lv==2)):
        sl=2**(h/12); n=int(round(9.3*sl/dt)); sh=base-h             # band of REVI j is heard in band j+sh of this rate
        j0,j1=max(0,-sh),min(NB,NB-sh)
        if j1-j0<30 or n<10 or 2*n+2>T: continue
        X=S[:,j0+sh:j1+sh]; X=X-X.mean(1,keepdims=True); key=(j0+sh,j1+sh)
        if key not in F: F.clear(); c=np.cumsum(np.r_[np.zeros((1,X.shape[1])),X],0); c2=np.cumsum(np.r_[0,(X.astype("f8")**2).sum(1)]); F[key]=(rfft(X,M,axis=0),c,c2)
        FX,c,c2=F[key]; m=T-n+1; e=np.sqrt(np.maximum(c2[n:]-c2[:-n]-((c[n:]-c[:-n])**2).sum(1)/n,.02*n*(j1-j0)))[:m]
        for back in (0,1):
            C=[]
            for k in range(3):
                g=(np.linspace(k*9.3+.1,(k+1)*9.3+.1,n,endpoint=False)/.0125).astype(int); w2=max(1,int(dt/sl/.0125)); q=np.stack([Q[i:i+w2,j0:j1].mean(0) for i in g]); q=dc(q); q=q[::-1] if back else q; q=q/np.sqrt((q**2).sum()); r=irfft((FX*np.conj(rfft(q.astype("f4"),M,axis=0))).sum(1),M)[:m]/e; C.append(r)
            if back: C=C[::-1]
            for k in (0,1):
                z=(C[k][:m-n]+C[k+1][n:m])/2
                if len(z): i=int(z.argmax()); o.append((h,back,float(z[i]),i*dt))
    return o
if __name__=="__main__":
    Q=query(); lim=float(sys.argv[4]) if len(sys.argv)>4 else 1e9; T0=time.time(); done=set()
    if os.path.exists(sys.argv[3]): done={l.split("\t")[0] for l in open(sys.argv[3])}
    L=sorted((l.rstrip("\n").split("\t") for l in open(sys.argv[2])),key=lambda r:float(r[1])); out=open(sys.argv[3],"a")
    for r in L:
        if r[0] in done or not 3<=float(r[1])<=lim: continue
        f=r[4] if r[4][0]=="/" else ROOT+r[4]; ok=0
        for lv,S in enumerate(spectra(f)):
            if len(S)<22: continue
            o=scan(logs(S),Q,lv)
            for b in (0,1):
                v=[q for q in o if q[1]==b]
                if v: q=max(v,key=lambda q:q[2]); out.write("%s\t%s\t%d\t%d\t%d\t%.4f\t%.1f\t%s\n"%(r[0],r[1],lv,b,q[0],q[2],q[3],r[4].split("/")[-1])); ok=1
        if not ok: out.write("%s\t%s\t-\t-\t-\t-\t-\t%s\n"%(r[0],r[1],r[4].split("/")[-1]))
        out.flush()
    print("done %.0f s, peak memory %d MB"%(time.time()-T0,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024))
