"""Step 3a: A and B against themselves, tick by tick (unknown ticks count for nothing).  python -B loops.py WORK > loops.txt
Pieces of 2^17 ticks (2.73 s at 48,000) every 2^16; likeness on ticks known in both; evened over pitch first. Luck: the piece backwards."""
import sys,numpy as np; from scipy.fft import rfft,irfft
W=sys.argv[1]+"/"; M=1<<17; R=48000
def even(x):
    N=len(x); F=rfft(x,workers=4); a=np.abs(F)**2; h=int(20*N/R); c=np.r_[0,np.cumsum(a)]; i=np.arange(len(a)); F=F/np.sqrt((c[np.minimum(i+h+1,len(a))]-c[np.maximum(i-h,0)])/(2*h+1)+1e-9); f=i*R/N; F[(f<60)|(f>12000)]=0; y=irfft(F,N,workers=4); return (y/y.std()).astype("f4")
def ctl():      # C3: noise, a loop of 7.3 s hidden in it, two levels
    g=np.random.default_rng(5); n=60*R; l=g.normal(size=int(7.3*R)); x=np.sign(np.tile(l,9)[:n]+1.0*g.normal(size=n)); return x
def run(nm,x):
    n=len(x); y=even(x.astype("f4")); N=1<<int(np.ceil(np.log2(n+M))); Y=rfft(y,N,workers=4); c=np.r_[0,np.cumsum(y.astype(float)**2)]; o=[]
    for p in range(0,n-M+1,M//2):
        q=y[p:p+M]; 
        if (x[p:p+M]!=0).mean()<.5: continue
        for bk in (0,1):
            t=q[::-1] if bk else q; s=irfft(Y*np.conj(rfft(t,N,workers=4)),N,workers=4)[:n-M+1]/np.sqrt((c[M:]-c[:-M])*(t@t)+1e-9); 
            if not bk: s[max(0,p-R//4):p+R//4]=0
            j=int(s.argmax()); u=s.copy(); u[max(0,j-960):j+960]=0; o.append((bk,p,j-p,s[j],u.max()))
    f=[t for t in o if not t[0]]; b=max(t[3] for t in o if t[0]); f1=sorted(f,key=lambda t:-t[3]); print("%s: %d pieces; backwards highest %.3f; best forwards: %s"%(nm,len(f),b,"; ".join("%.3f at %.2f s, %+.4f s (next %.3f)"%(t[3],t[1]/R,t[2]/R,t[4]) for t in f1[:6])))
    g=[(t,u) for t,u in zip(f,f[1:]) if abs(t[2]-u[2])<=96 and min(t[3],u[3])>=max(.15,1.5*b)]; print("   neighbours in line over the mark: %d %s"%(len(g),[("%.2f"%(t[1]/R),"%.4f"%(t[2]/R)) for t,u in g[:10]]))
A=np.load(W+"A.npy")[84270:3293715]; B=np.load(W+"B.npy")[:7776952]
run("control: hidden loop of 7.3 s",ctl()); run("sound A",A); run("sound B",B)
