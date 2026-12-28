"""Step 1. Is there a clock in the band under 365 Hz? python -B clock.py plant | real [numbers]
 1a images: spectrum below the edge against its mirror above it (R-f), for R 500 to 1,000. 1b moments of steepest change folded at R.
 A stretch passes in a test if its highest R beats the highest of 20 versions with pieces of 5 ms shuffled. A soundtrack passes if 3 stretches pass with one R within 0.1%."""
from lib import *; from scipy.signal import butter,sosfiltfilt,find_peaks
T=10; N=T*SR; rng=np.random.default_rng(3); Q=2*N; df=SR/Q; LO,HI=500.,1000.
def images(x,lo=LO,hi=HI):
    X=np.fft.rfft((x-x.mean())*np.hanning(len(x)),Q)[:int(hi/df)+2]; K=np.arange(int(lo/df),int(hi/df)); out=np.zeros(len(K))
    for j,k in enumerate(K):
        a=np.arange(int(k*.3),int(k*.5)-int(3/df)); u=X[k-a]*X[a]                    # pairs f (0.3 to 0.5 R, 3 Hz away from the middle) and R - f
        out[j]=abs(u.sum())/(abs(u).sum()+1e-20)
    return K*df,out
def changes(x,lo=LO,hi=HI):
    X=np.fft.rfft(x-x.mean()); f=np.fft.rfftfreq(len(x),1/SR); X[(f<5)|(f>365)]=0; y=np.fft.irfft(X,len(x)); d=abs(np.gradient(y)); p,_=find_peaks(d); p=p[d[p]>np.median(d[p])]
    e=np.zeros(Q); e[p]=1; K=np.arange(int(lo/df),int(hi/df)); return K*df,abs(np.fft.rfft(e))[K]/max(len(p),1)
def shuffle(x): n=int(.005*SR); m=len(x)//n; return x[:m*n].reshape(m,n)[rng.permutation(m)].ravel()
def judge(tag,sig,lo=LO,hi=HI,nsh=20):
    for nm,fn in (("images",images),("changes",changes)):
        H=[]
        for t in range(0,len(sig)-N+1,N):
            x=sig[t:t+N].astype(float)
            if x.std()<.003: continue
            K,v=fn(x,lo,hi); i=v.argmax(); s=0
            for _ in range(nsh):
                s=max(s,fn(shuffle(x),lo,hi)[1].max())
                if s>=v[i]: break                                   # has failed already
            H.append((K[i],v[i],s,t/SR))
        P_=[h for h in H if h[1]>h[2]]; best=max([sum(abs(g[0]/h[0]-1)<1e-3 for g in P_) for h in P_],default=0)
        print(tag,nm,"stretches",len(H),"above shuffled",len(P_),"most with one R",best,"CLOCK" if best>=3 else "-","|"," ".join("%.2f:%.3f/%.3f"%h[:3] for h in H),flush=True)
if __name__=="__main__":
    if sys.argv[1]=="real":
        for k in map(int,sys.argv[2:]) if len(sys.argv)>2 else REP:
            x=load(k)
            for c in (0,1): judge("%s %s"%(k,"LR"[c]),x[c])
    else:
        f0=np.load(W/"H.npz"); Hf,H=f0["f"],f0["H"]; base=load(45)[0][:60*SR].astype(float); n=len(base); f=np.fft.rfftfreq(n,1/SR); G=np.interp(f,Hf,abs(H)/np.median(abs(H)[(Hf>250)&(Hf<350)])); G[f>2600]=0
        B=np.fft.rfft(base); band=np.fft.irfft(B*((f>5)&(f<361)),n).std(); R=760.37; v=rng.integers(0,256,int(n/SR*R)+4)/128.-1; u=np.arange(n)/SR*R
        hold=v[u.astype(int)]; line=np.interp(u,np.arange(len(v)),v); q=np.fft.irfft(np.fft.rfft(hold)*(f<.475*R),n)
        for nm,s in (("hold",hold),("line",line),("low-pass",q)):
            for db in (0,-10):
                s1=np.fft.irfft(np.fft.rfft(s)*G,n); b=np.fft.irfft(np.fft.rfft(s1)*((f>5)&(f<361)),n).std(); y=base+s1*band/b*10**(db/20); y*=.9/abs(y).max(); fn=str(W/"plant.ogg")
                subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-ac","2","-c:a","libvorbis","-q:a","4",fn],input=y.astype("<f4").tobytes(),check=True); judge("PLANTED BY US %s %d dB"%(nm,db),load(fn)[0])
