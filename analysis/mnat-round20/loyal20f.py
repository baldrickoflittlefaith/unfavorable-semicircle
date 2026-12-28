"""loyal20f.py REPO WORK TUNES : is anything besides the song in LOYAL, once the shift of the wave is allowed for? Marks 4e in CHECKS.txt"""
import sys,numpy as np
from scipy.signal import fftconvolve
s_=open(__file__.replace('20f','20c')).read(); i=s_.index('def fir'); j=s_.index('def judge'); exec(open(__file__.replace('20f','20b')).read().split("print('sides of LOYAL")[0]); exec(s_[i:j])
def bal(p,y,t,b): u=y[t]>0; q=p[t]>b; return (q[u].mean()+(~q[~u]).mean())/2
def judge(name,L,show=False):
    y=fast(L)[:,0]; X=pv.sum(1); k,s=lag(y-y.mean(),X); a=max(0,-k); n=min(len(X)-a,len(y)-k-a); y=s*y[k+a:k+a+n]; q=pv[a:a+n]; sec=(np.arange(n)//r)%2; ed=np.arange(n)%r; tr=(sec==0)&(ed>1200); te=(sec==1)&(ed>1200)&(ed<r-1200); K=1023
    x=q.sum(1); x=x/x.std(); g=np.linspace(-3,3,121); b0=g[int(np.argmax([bal(x,y,tr,b) for b in g]))]; r0=bal(x,y,te,b0)
    m=y[tr].mean(); w=sec==0; d=K//2; Y=np.r_[np.zeros(d),(y-m)*w]; XX=[np.r_[q[:,c]*w,np.zeros(d)] for c in(0,1)]; h=fir(XX,Y); p=(fftconvolve(np.r_[q[:,0],np.zeros(d)],h[0])+fftconvolve(np.r_[q[:,1],np.zeros(d)],h[1]))[d:d+n]; p/=p.std(); b1=g[int(np.argmax([bal(p,y,tr,b) for b in g]))]; r1=[bal(p,y,te&(np.arange(n)//(n//2+1)==c),b1) for c in(0,1)]
    print('%-26s high %.3f | border %+.2f, balanced agreement %.3f | with filter: border %+.2f, %.3f %.3f'%(name,(y>0).mean(),b0,r0,b1,*r1),flush=True); return p,y,b1,te,h,n
p,y,b1,te,h,n=judge('LOYAL',L); H=(y>0).mean(); np.savez(W+'/lf.npz',p=p,y=y,b=b1,h0=h[0],h1=h[1])
F=np.abs(np.fft.rfft(h[0]+h[1],4096)); f=np.fft.rfftfreq(4096,1/r); print('filter, dB against 400 Hz:',' '.join('%d:%+.0f'%(z,20*np.log10(F[np.abs(f-z).argmin()]/F[np.abs(f-400).argmin()])) for z in(50,100,200,400,800,1500,2500,4000)))
e=(p>b1)!=(y>0); z=np.array([e[i*r//2:(i+1)*r//2].mean() for i in range(2*n//r)]); l=np.array([p[i*r//2:(i+1)*r//2].std() for i in range(2*n//r)]); print('disagreement by half second: 10%%, 50%%, 90%%: %.3f %.3f %.3f; likeness with the loudness of the song %.2f'%(*np.quantile(z,(.1,.5,.9)),np.corrcoef(z,l)[0,1]))
v=np.load(U+'/fdr.npy').astype(float); v=v if v.ndim==1 else v.mean(-1); v=resample_poly(v,1,2); v=np.resize(v,len(pv)); no=np.random.default_rng(7).normal(size=len(pv)); m=pv.sum(1); m=m/m.std(); Z=np.zeros((20*R,2))
for kind,u in(('song alone',None),('voice',v/v.std()),('noise',no)):
    for db in((0,) if u is None else(-20,-10,0,6)):
        x=m if u is None else m+u*10**(db/20); hh=np.where(x>np.quantile(x,1-H),.7,-.7); t=np.arange(int(len(hh)/r*SP*R))/(R*SP)*r; s=-hh[np.minimum(t.astype(int),len(hh)-1)]; wavfile.write(W+'/pf.wav',R,np.stack([s,s],1).astype('f4')); ff(['-i',W+'/pf.wav','-c:a','libvorbis','-b:a','128k',W+'/pf.ogg']); judge('plant '+kind+('' if u is None else f' {db:+d} dB'),np.vstack([Z,dec(W+'/pf.ogg'),Z]))
