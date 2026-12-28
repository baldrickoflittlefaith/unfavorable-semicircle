"""Step 1b, 1c: agreement of copies 1 and 2 by pitch and by time, and what is left of it when only the coding is at work.  python -B coherence.py WORK > coherence.txt"""
import sys,numpy as np
W=sys.argv[1]+"/"; X=np.memmap(W+"j.s16","i2","r"); R=44100; D=159179948; n=16384; w=np.hanning(n); f=np.fft.rfftfreq(n,1/R); fr=.3937
sh=np.exp(2j*np.pi*f*fr/R); ed=[20,40,80,125,160,200,250,315,400,450,500,630,900,1250,2500,5000]
def co(t0,t1,off=0,step=10):
    S=0
    for t in np.arange(t0,t1,step):
        for i in range(4):
            a=int(t*R)+i*n; x=np.fft.rfft(X[a:a+n]*w); y=np.fft.rfft(X[a+D+off:a+D+off+n]*w)*sh; q=np.array([y*np.conj(x),np.abs(x)**2,np.abs(y)**2]); S=S+q
    return [np.abs(S[0][k].sum())/np.sqrt(S[1][k].real.sum()*S[2][k].real.sum()) for k in [(f>=a)&(f<b) for a,b in zip(ed,ed[1:])]]
print("pitch, Hz:         "," ".join("%9s"%("%d-%d"%q) for q in zip(ed,ed[1:])))
for nm,a,b,o in (("copies 1 and 2",95,3520,0),("laid 7 s wrong",95,3520,7*R)): print("%-19s"%nm," ".join("%9.2f"%v for v in co(a,b,o)))
t=np.arange(95,3500,300); print("by time, 20-450 Hz (every 5 minutes):"," ".join("%.2f"%np.mean(co(q,q+290,0,10)[:9]) for q in t))
A=np.load(W+"A.npy").astype(float); B=np.load(W+"B.npy").astype(float); P0,P1,O=84275,3293700,3369744; c=lambda x,y:np.corrcoef(x,y)[0,1]
print("likeness that two sounds of equal height must give, from A and B themselves: %.3f"%c(A[P0:P1]+B[P0:P1],A[P0:P1]+B[P0+O:P1+O]))
v=np.fromfile(W+"jv.f4","f4"); m=slice(P0,P1); m2=slice(P0+O,P1+O); same=B[m]==B[m2]; print("ticks where B happens to be the same in both copies: %.1f%%; there the two copies agree at %.4f, elsewhere %.3f"%(100*same.mean(),c(v[m][same],v[m2][same]),c(v[m][~same],v[m2][~same])))
