"""16-bit values, sides in turn, both byte orders, every starting byte, both sides judged together. python -I -B seek4.py CORPUS(.bin) OUT PIECES SHARE/OF LIST(start, size)   prints places and scores only"""
import sys,os,numpy as np
from scipy.fft import rfft,irfft
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); A=sys.argv; sys.argv=["x","",""]+[A[3]]
from seek import T,hp,P
np_,ns,nf,m=P.shape; Q=np.concatenate([P,P[:1,:,:,::-1]]).transpose(0,2,1,3).reshape(-1,2,m); Q=np.stack([[hp(s) for s in q] for q in Q]).astype("f4"); Q-=Q.mean(2,keepdims=True); Q/=np.sqrt((Q**2).sum((1,2),keepdims=True))      # (piece, phase) x side x values
N=2**17; F=np.conj(rfft(Q,N,axis=2)); STEP=4*(N-m); D=np.memmap(A[1]+".bin","u1","r"); j,J=map(int,A[4].split("/")); out=open(A[2],"a"); best=np.zeros(len(Q)); q=done=0
for l in open(A[5]):
    s0,z=map(int,l.split("\t")[:2])
    for a in range(s0,s0+z,STEP):
        q+=1
        if q%J!=j: continue
        d=np.asarray(D[a:min(a+4*N+3,s0+z)]); done+=min(len(d),STEP)
        for o in range(4):
            k=(len(d)-o-2)//4
            if k<2*m: continue
            u=d[o:o+4*k]; x=np.stack([hp(T["s8"][u[0::4]]),hp(T["s8"][u[2::4]])])[:,:N]; n=x.shape[1]-m+1
            if x.std()<1: continue
            c=np.r_[0,np.cumsum((x.astype("f8")**2).sum(0))]; e=np.sqrt(np.maximum(c[m:]-c[:-m],2*m*100)).astype("f4"); r=irfft((F*rfft(x,N,axis=1)[None]).sum(1),N,axis=1)[:,:n]/e; i=r.argmax(1); v=r[np.arange(len(r)),i]; best=np.maximum(best,v)
            for w in np.flatnonzero(v>.55): out.write("q16\t%s\t%d\t%d\t%.3f\n"%("back" if w//nf==np_ else "fwd",w//nf%np_,a+o+4*int(i[w]),v[w])); out.flush()
out.write("#read %.3f GB, best forwards %s, backwards %.2f\n"%(done/1e9," ".join("%.2f"%b for b in best[:np_*nf].reshape(-1,nf).max(1)),best[np_*nf:].max())); out.close()
