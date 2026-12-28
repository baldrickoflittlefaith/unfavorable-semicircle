"""As seek2.py, one byte a value, each side of the sound by itself. python -I -B seek3.py CORPUS(.bin) OUT FORMATS(u8,s8) PIECES SHARE/OF LIST(start, size) [LIMIT]"""
import sys,os,numpy as np
from scipy.fft import rfft,irfft
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); A=sys.argv; sys.argv=["x","",""]+[A[4]]
from seek import T,hp,P,W
np_,ns,nf,m=P.shape; LIM=float(A[7]) if len(A)>7 else .6; Q=np.concatenate([P,P[:,:,:,::-1]]).reshape(-1,m); Q=np.stack([hp(q) for q in Q]); Q-=Q.mean(1,keepdims=True); Q/=np.sqrt((Q**2).sum(1,keepdims=True))   # way, piece, side, phase
N=2**18; F=np.conj(rfft(Q.astype("f4"),N,axis=1)); BL=N-m; D=np.memmap(A[1]+".bin","u1","r"); S=[tuple(map(int,l.split("\t")[:2])) for l in open(A[6])]; j,J=map(int,A[5].split("/")); out=open(A[2],"a"); best=np.zeros(len(Q)); q=0
for s0,z in S:
    for a in range(s0,s0+z,BL):
        q+=1
        if q%J!=j: continue
        d=np.asarray(D[a:min(a+N,s0+z)])
        if len(d)<4*m: continue
        p=np.bincount(d,minlength=256)/len(d); p=p[p>0]
        if -(p*np.log2(p)).sum()>7.98: continue
        for fm in A[3].split(","):
            x=hp(T[fm][d]); n=len(x)-m+1
            if x.std()<1: continue
            c=np.r_[0,np.cumsum(x.astype("f8")**2)]; e=np.sqrt(np.maximum(c[m:]-c[:-m],m*60)).astype("f4"); G=rfft(x,N)
            for b in range(0,len(Q),16):
                r=irfft(F[b:b+16]*G,N,axis=1)[:,:n]/e; i=r.argmax(1); v=r[np.arange(len(r)),i]; best[b:b+16]=np.maximum(best[b:b+16],v)
                for k in np.flatnonzero(v>LIM): w=b+k; out.write("%s\t%s\t%d%s\t%d\t%.3f\n"%(fm,("fwd","back")[w//(np_*ns*nf)],w//(ns*nf)%np_,"LR"[w//nf%ns],a+int(i[k]),v[k]))
        out.flush()
out.write("#best "+" ".join("%.2f"%v for v in best.reshape(-1,nf).max(1))+"\n"); out.close()
