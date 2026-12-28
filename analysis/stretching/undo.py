"""Follow SoundTouch's reader through a stretched sound, piece by piece, and put the pieces back where they came from.
undo.py PIECE_STEP OUT.npz FILE START SECONDS      Prints the steady slowing; saves the path and the sound put back together."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.signal import butter,sosfiltfilt
from scipy.fft import rfft,irfft,next_fast_len
from real import read
OV=352
def pair(A,B,lo,hi):
    """B is the next piece. How many samples further on in the original does B start than A? Returns shift, match, second-best match."""
    n=len(A); N=next_fast_len(2*n); r=irfft(np.conj(rfft(B,N))*rfft(A,N),N); d=np.arange(lo,hi); ca=np.r_[0,np.cumsum(A*A)]; cb=np.r_[0,np.cumsum(B*B)]
    m=n-np.abs(d); ea=ca[np.where(d>=0,n,n+d)]-ca[np.maximum(d,0)]; eb=np.where(d>=0,cb[np.maximum(m,0)],cb[n]-cb[np.minimum(-np.minimum(d,0),n)]); q=r[d%N]/np.sqrt(ea*eb+1e-12); i=int(q.argmax()); far=np.abs(d-d[i])>40; return d[i],q[i],q[far].max()
def follow(x,S,lo=-1150,hi=None):
    hi=hi or int(S*.8); y=sosfiltfilt(butter(3,[150,9000],'band',fs=44100,output='sos'),x); K=(len(y)-S)//S-1; use=np.linspace(0,K-1,min(K,40)).astype(int)
    f=lambda p,ks:np.mean([pair(y[k*S+p+OV:(k+1)*S+p],y[(k+1)*S+p+OV:(k+2)*S+p],lo,hi)[1] for k in ks]); ph=np.arange(0,S,172); s=[f(p,use) for p in ph]; p0=ph[int(np.argmax(s))]; ph2=np.arange(p0-172,p0+173,24)%S; s2=[f(p,use) for p in ph2]; p=int(ph2[int(np.argmax(s2))])
    K=(len(y)-p)//S-1; R=np.array([pair(y[k*S+p+OV:(k+1)*S+p],y[(k+1)*S+p+OV:(k+2)*S+p],lo,hi) for k in range(K)]); return p,R,min(s),max(s2)
def rebuild(x,S,p,pos):
    pos=np.round(pos-pos.min()).astype(int); o=np.zeros(pos.max()+S); w=np.zeros_like(o); h=np.hanning(S-OV+2)[1:-1]
    for k,q in enumerate(pos):
        b=x[k*S+p+OV:(k+1)*S+p]
        if len(b)==S-OV: o[q:q+S-OV]+=b*h; w[q:q+S-OV]+=h
    return o/np.maximum(w,1e-3)
if __name__=='__main__':
    S,out,f,a,d=int(sys.argv[1]),sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5]); x=read(f,a,d,0); p,R,worst,best=follow(x,S); good=R[:,1]>.8; med=np.median(R[good,0]) if good.any() else np.nan; D=np.where(good,R[:,0],med); pos=np.r_[0,np.cumsum(D)]
    print(os.path.basename(f),'from',a,'s,',d,'s; pieces',len(R),'; joins at',p,'of',S,'; match there %.3f, at the worst place %.3f'%(best,worst)); print('  pieces matching the next at .8 or more: %.3f, middle match %.3f; second best %.3f'%(good.mean(),np.median(R[:,1]),np.median(R[:,2])))
    if good.any(): print('  reader moves on by: mean over good pieces %.2f samples -> slowed %.2f times; middle %.0f; lowest %.0f highest %.0f; 9 in 10 within %.0f to %.0f'%(D[good].mean(),S/D[good].mean(),med,R[good,0].min(),R[good,0].max(),*np.percentile(R[good,0],[5,95])))
    n=max(1,len(D)//8); print('  by eighths, mean step:',' '.join('%.0f'%D[i:i+n][good[i:i+n]].mean() if good[i:i+n].any() else '-' for i in range(0,len(D),n)),'| good:',' '.join('%.2f'%good[i:i+n].mean() for i in range(0,len(D),n)))
    o=rebuild(x,S,p,pos); np.savez(out,path=pos,step=R[:,0],match=R[:,1],start=p,sound=o.astype('f4')); print('  put back together: %.2f s'%(len(o)/44100))
