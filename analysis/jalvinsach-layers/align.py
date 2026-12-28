"""Step 1: distance of the copies every 10 s, coherence by pitch and time, level, extremes.  WORK holds j.s16 (44,100 a second, mono).  python -B align.py WORK > align.txt"""
import sys,numpy as np; from scipy.fft import rfft,irfft
W=sys.argv[1]+"/"; R=44100; X=np.memmap(W+"j.s16","i2","r"); D12,D23=159179948.370,161174242.122; N=1<<18; f=np.fft.rfftfreq(2*N,1/R)
def white(F):
    a=np.abs(F)**2; h=40; c=np.r_[0,np.cumsum(a)]; i=np.arange(len(a)); lo=np.maximum(i-h,0); hi=np.minimum(i+h+1,len(a)); F=F/np.sqrt((c[hi]-c[lo])/(hi-lo)+1e-9); F[(f<100)|(f>2000)]=0; return F
def lag(p,D):
    q=int(round(p+D)); a=X[p:p+N].astype(float); b=X[q:q+N].astype(float)
    if p<0 or len(b)<N or a.std()<1 or b.std()<1: return None
    w=np.hanning(N); A=white(rfft((a-a.mean())*w,2*N)); B=white(rfft((b-b.mean())*w,2*N)); r=irfft(B*np.conj(A)); r/=np.sqrt((irfft(A)**2).sum()*(irfft(B)**2).sum()); z=np.r_[r[-3000:],r[:3001]]; k=int(z.argmax()); s=z.copy(); s[max(0,k-60):k+60]=0
    if k in(0,6000): return None
    return p/R,q-p+k-3000+(z[k-1]-z[k+1])/(2*(z[k-1]-2*z[k]+z[k+1])),z[k],s.max()
if __name__=="__main__":
    print("samples",len(X),"seconds %.3f"%(len(X)/R)); h=sum(np.bincount(X[a:a+10**7].astype("i4")+32768,minlength=65536) for a in range(0,len(X),10**7)); nz=np.nonzero(h)[0]; print("lowest %d (%d values), highest %d (%d values), at full scale %d; mean %.2f, rms %.1f"%(nz[0]-32768,h[nz[0]],nz[-1]-32768,h[nz[-1]],h[0]+h[-1],X[::7].mean(),X[::7].astype(float).std()))
    print("rms by 5 minutes:"," ".join("%.0f"%X[a:a+300*R].astype(float).std() for a in range(0,len(X),300*R)))
    out=open(W+"lags.tsv","w")
    for nm,p0,p1,D in (("1-2",0,D12,D12),("2-3",D12,1e12,D23),("1-3",0,1e12,D12+D23)):
        L=np.array([g for g in (lag(int(p),D) for p in np.arange(p0,min(p1,len(X)-D-N),10*R)) if g]); [out.write("%s\t%.3f\t%.4f\t%.4f\t%.4f\n"%(nm,*l)) for l in L]
        ok=L[:,2]>1.5*L[:,3]; md=np.median(L[ok,1]); n=np.abs(L[ok,1]-md); K=L[ok][n<1]; s=np.polyfit(K[:,0],K[:,1],1)[0]*3600
        print("%s: %d places, %d clear; distance %.4f samples = %.7f s; within 0.1 sample %.1f%%, within 0.5 %.1f%%, spread %.4f; slope %.4f sample an hour; peak %.3f, next %.3f; clear from %.0f to %.0f s"%(nm,len(L),ok.sum(),md,md/R,100*(n<.1).mean(),100*(n<.5).mean(),K[:,1].std(),s,np.median(L[ok,2]),np.median(L[ok,3]),L[ok,0].min(),L[ok,0].max()))
        print("   not clear at (s):"," ".join("%.0f"%t for t in L[~ok,0])[:900])
