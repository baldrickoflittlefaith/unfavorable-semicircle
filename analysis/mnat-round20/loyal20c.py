"""loyal20c.py REPO WORK TUNES : does a fixed filter before the overload explain why LOYAL's sign is not the song's? Marks 4c in CHECKS.txt"""
import sys,re,numpy as np
src=open(__file__.replace('20c','20b')).read().split("print('sides of LOYAL")[0]; exec(src)     # the readers of loyal20b.py
from scipy.signal import fftconvolve,butter,sosfilt
from scipy.linalg import solve_toeplitz
def fir(X,y,K=1023,lam=1e-3):
    """least squares filter of both sides; block normal equations by correlations"""
    N=len(y); m=2**int(np.ceil(np.log2(2*N))); F=[np.fft.rfft(x,m) for x in X]; Y=np.fft.rfft(y,m); G=np.zeros((2*K,2*K)); b=np.zeros(2*K); i=np.arange(K)
    for a in(0,1):
        c=np.fft.irfft(Y*np.conj(F[a]),m); b[a*K:(a+1)*K]=c[i]
        for d in(0,1): c=np.fft.irfft(F[a]*np.conj(F[d]),m); G[a*K:(a+1)*K,d*K:(d+1)*K]=c[(i[None]-i[:,None])%m] if a<=d else 0
    G[K:,:K]=G[:K,K:].T; G+=lam*np.trace(G)/(2*K)*np.eye(2*K); h=np.linalg.solve(G,b); return h[:K],h[K:]
def judge(name,L,save=None):
    y=fast(L)[:,0]; k,s=lag(y,pv.sum(1)); K=1023; k-=K//2; n=min(len(pv),len(y)-k)-K; Y=y[k:k+n+K]; XX=[np.r_[pv[:n,0],np.zeros(K)],np.r_[pv[:n,1],np.zeros(K)]]
    sec=(np.arange(n+K)//r)%2; w=sec==0; res=[]
    # fit on even seconds only: the target is silenced elsewhere, and so is the source with it
    best=None
    h=fir([x*w for x in XX],Y*w); p=fftconvolve(XX[0],h[0])[:n]+fftconvolve(XX[1],h[1])[:n]; Yn=Y[:n]; t=sec[:n]==1; edge=(np.arange(n)%r>K); t=t&edge
    g=np.argsort(np.argsort(np.abs(p)))*10//n; ag=np.sign(p-0*p)==np.sign(Yn); v=[ag[t&(g==i)].mean() for i in range(10)]; half=[ag[t&(g==9)&(np.arange(n)//(n//2+1)==j)].mean() for j in(0,1)]
    print('%-34s'%name,'by loudness',' '.join('%.3f'%q for q in v),'| loudest tenth, halves %.3f %.3f'%tuple(half),'| likeness %.3f'%np.corrcoef(p[t],Yn[t])[0,1],flush=True)
    if save: np.savez(save,p=p,y=Yn,h0=h[0],h1=h[1])
judge('LOYAL',L,W+'/loyalfit.npz')
q=pv; v=np.load(U+'/fdr.npy').astype(float); v=v if v.ndim==1 else v.mean(-1); v=resample_poly(v,1,2)[:len(q)]; v=np.pad(v,(0,len(q)-len(v)))
lo=butter(1,200,fs=r,output='sos'); hi=butter(1,3000,btype='high',fs=r,output='sos'); m=q.sum(1); m=m+3*sosfilt(lo,m)-.75*sosfilt(hi,m)
for db in(None,-20,-10,0):
    x=m if db is None else m+v/v.std()*m.std()*10**(db/20); hh=np.clip(x/x.std()*30,-1,1)*.95; t=np.arange(int(len(hh)/r*SP*R))/(R*SP)*r; s=-hh[np.minimum(t.astype(int),len(hh)-1)]; wavfile.write(W+'/pl2.wav',R,np.stack([s,s],1).astype('f4')); ff(['-i',W+'/pl2.wav','-c:a','libvorbis','-b:a','128k',W+'/pl2.ogg']); z=dec(W+'/pl2.ogg'); judge('plant, filtered song '+('alone' if db is None else f'+ voice {db} dB'),np.vstack([np.zeros((20*R,2)),z,np.zeros((20*R,2))]))
