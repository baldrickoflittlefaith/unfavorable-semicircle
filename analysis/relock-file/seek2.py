"""As seek.py, for values of ONE byte taken by left and right in turn, on many files at once. Both sides are judged together.
python -I -B seek2.py CORPUS(.bin) OUT FORMATS(u8,s8,q16,q24) PIECES SHARE/OF LIST(start, size)    prints places in the corpus and scores only"""
import sys,os,numpy as np
from scipy.fft import rfft,irfft
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); A=sys.argv; sys.argv=["x","",""]+[A[4]]
from seek import T,hp,P,W
np_,ns,nf,m=P.shape; Q=np.concatenate([P,P[:,:,:,::-1]]).astype("f4"); Q=np.stack([[[hp(Q[i,c,f]) for f in range(nf)] for c in (0,1)] for i in range(2*np_)]); Q-=Q.mean(3,keepdims=True); Q/=np.sqrt((Q**2).sum((1,3),keepdims=True)); Q=Q.transpose(0,2,1,3).reshape(-1,2,m)   # (way, piece, phase) x side x values
N=2**18; F=np.conj(rfft(Q,N,axis=2)); BL=N-m; D=np.memmap(A[1]+".bin","u1","r"); S=[tuple(map(int,l.split("\t")[:2])) for l in open(A[6])]; j,J=map(int,A[5].split("/")); out=open(A[2],"a"); best=np.zeros(len(Q))
def blocks():
    """blocks of the files, without evenly spread (compressed) ones"""
    q=0
    for s0,z in S:
        for a in range(s0,s0+z,2*BL):
            q+=1
            if q%J!=j: continue
            d=np.asarray(D[a:min(a+2*N+1,s0+z)])
            if len(d)<4*m: continue
            p=np.bincount(d,minlength=256)/len(d); p=p[p>0]
            if -(p*np.log2(p)).sum()<7.98: yield q,a,d
for q,a,d in blocks():
    for fm in A[3].split(","):
        for o in range({"q16":4,"q24":6}.get(fm,2)):
            if fm=="q24": u=d[o:o+6*((len(d)-o)//6)]; x=np.stack([hp(T["s8"][u[0::6]]),hp(T["s8"][u[3::6]])])[:,:N]      # 24 bits
            elif fm=="q16": u=d[o:o+4*((len(d)-o-3)//4)]; x=np.stack([hp(T["s8"][u[0::4]]),hp(T["s8"][u[2::4]])])[:,:N]      # 16 bits, sides in turn: the high bytes decide (either byte order)
            else: u=d[o:o+2*((len(d)-o)//2)]; x=np.stack([hp(T[fm][u[0::2]]),hp(T[fm][u[1::2]])])[:,:N]
            n=x.shape[1]-m+1
            if x.std()<1: continue
            c=np.r_[0,np.cumsum((x.astype("f8")**2).sum(0))]; e=np.sqrt(np.maximum(c[m:]-c[:-m],2*m*100)).astype("f4"); G=rfft(x,N,axis=1)
            for b in range(0,len(Q),16):
                r=irfft((F[b:b+16]*G[None]).sum(1),N,axis=1)[:,:n]/e; i=r.argmax(1); z=r[np.arange(len(r)),i]; best[b:b+16]=np.maximum(best[b:b+16],z)
                for k in np.flatnonzero(z>.55):
                    w=(b+k)//nf; at=a+o+{'q16':4,'q24':6}.get(fm,2)*int(i[k]); out.write("%s\t%s\t%d\t%d\t%.3f\n"%(fm,("fwd","back")[w//np_],w%np_,at,z[k]))
    out.flush()
out.write("#best "+" ".join("%.2f"%v for v in best.reshape(2,np_,nf).max(2).ravel())+"\n"); out.close()
