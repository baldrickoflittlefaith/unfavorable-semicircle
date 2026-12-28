"""1c: do the averaged recordings overlap each other? Every 4 s piece (each 2 s) of each average against all averages, forwards and backwards, evened out, 60-1500 Hz without 625 multiples. python ends.py WORK > ends.txt"""
import sys,numpy as np; from scipy.ndimage import uniform_filter1d
R=8820; A={}
for k in ("long","early","late"):
    x=np.load(sys.argv[1]+"/avg_%s.npz"%k)["avg"].astype(float); n=8*R; w=np.sqrt(np.hanning(n+1)[:n]); y=np.zeros(len(x)+n); f=np.fft.rfftfreq(n,1/R); m=(f<60)|(f>1500)|(abs(f-625)<8)|(abs(f-1250)<8); x=np.r_[x,np.zeros(n)]
    for i in range(0,len(x)-n,n//2): F=np.fft.rfft(x[i:i+n]*w); F/=np.sqrt(uniform_filter1d(abs(F)**2,33)+1e-3); F[m]=0; y[i:i+n]+=np.fft.irfft(F,n)*w
    A[k]=y[:len(x)-n]
Q=4*R
for k,x in A.items():
    for h,z in A.items():
        L=len(z)+Q; F=1<<int(np.ceil(np.log2(L))); Z=np.fft.rfft(z,F); c2=np.r_[0,np.cumsum(z*z)]; e=np.sqrt(c2[Q:]-c2[:-Q]); e=np.maximum(e,.3*np.median(e)); o=[]; bk=[]
        for i in range(R,len(x)-Q,2*R):
            p=x[i:i+Q]; s=np.linalg.norm(p)
            if s<.3*np.median(e): continue
            for d in (1,-1):
                r=np.fft.irfft(Z*np.conj(np.fft.rfft(p[::d],F)),F)[:len(e)]/e/s
                if h==k: r[max(0,i-R//2):i+R//2]=0
                j=int(r.argmax()); (o if d>0 else bk).append((r[j],i/R,j/R))
        mk=max(b[0] for b in bk); g=[q for q in o if q[0]>mk]; print("%s in %s: backwards best %.3f; pieces over it %d of %d:"%(k,h,mk,len(g),len(o)),"; ".join("%.0f s = %.2f s (%+.2f) %.2f"%(q[1],q[2],q[2]-q[1],q[0]) for q in g[:40]))
