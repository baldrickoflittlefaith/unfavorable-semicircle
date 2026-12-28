import sys,numpy as np
S=__import__("os").environ["B49999"]+"/"; sr=44100; n=2048; w=np.hanning(n); f=np.fft.fftfreq(n,1/sr)
def st(x): k=(len(x)-n)//(n//2)+1; return np.fft.fft(x[np.arange(n)[None]+np.arange(k)[:,None]*(n//2)]*w,axis=1)
def coh1(x,r):
    X=st(x); t=np.arange(len(x))/sr; o=[]
    b=(f<-.1*r)&(f>-.45*r)
    for e in (1,.973,.984,.991,1.008,1.017,1.029):
        Y=st(x*np.exp(-2j*np.pi*r*e*t)); c=np.abs((Y*X.conj()).mean(0))**2/((np.abs(X)**2).mean(0)*(np.abs(Y)**2).mean(0)); o.append(np.median(c[b]))
    return o[0],max(o[1:])
if __name__=="__main__":
    a=np.memmap(S+"a.f32","<f4").reshape(-1,2); R=(600,1200,1250,2400,2500,4800,5000)
    for ch in (1,0):
        print("side","LR"[ch],"rates",R)
        for T in range(0,1320,10):
            x=np.array(a[T*sr:(T+10)*sr,ch],float); x-=x.mean(); print("%4d "%T+" ".join("%.2f/%.2f"%coh1(x,r) for r in R),flush=True)
