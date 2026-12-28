"""loyal20b.py REPO WORK TUNES : is anything besides the song in the part of LOYAL that the preview covers? Marks 4b in CHECKS.txt"""
import sys,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
P,W,U=sys.argv[1:4]; SP=12.10595; R=44100; r=22050
def ff(a,inp=None): return subprocess.run(['ffmpeg','-nostdin','-v','error','-y']+a,capture_output=True,stdin=subprocess.DEVNULL).stdout
def dec(f,*x,rate=R): return np.frombuffer(ff([*x,'-i',f,'-map','0:a:0','-ac','2','-ar',str(rate),'-f','f32le','-']),'<f4').reshape(-1,2).astype(float)
pv=dec(P+'/sources/reference-files/itunes/fairy-tail-theme-preview.m4a',rate=r)
A=43.3272*SP; T0=A-20; L=dec(P+'/one-offs/ot-channel/LOYAL.webm','-ss',str(T0),'-t',str(30*SP+60))
def fast(L,sp=SP):
    n=int(len(L)/R/sp*r); w=int(R*sp/r)                       # mean over one step of the first rate, then its value
    c=np.cumsum(np.vstack([np.zeros((1,2)),L]),0); e=(np.arange(n)*sp*R/r); f=lambda q:np.stack([np.interp(q,np.arange(len(c)),c[:,k]) for k in(0,1)],1); return (f(e+w/2)-f(e-w/2))/w
def lag(y,x):
    m=2**int(np.ceil(np.log2(len(y)+len(x)))); c=np.fft.irfft(np.fft.rfft(y,m)*np.conj(np.fft.rfft(x,m)),m); k=int(np.abs(c).argmax()); return (k if k<m//2 else k-m),np.sign(c[k])
def report(name,L,pv,quiet=False):
    y=fast(L); best=None
    for sy,Y in(('left',y[:,0]),('right',y[:,1]),('sum',y.sum(1))):
        for sx,X in(('left',pv[:,0]),('right',pv[:,1]),('sum',pv.sum(1))):
            k,s=lag(Y,X); a=max(0,-k); m=min(len(X)-a,len(Y)-k-a); Yk=Y[k+a:k+a+m]; Xk=X[a:a+m]; g=np.argsort(np.argsort(np.abs(Xk)))*10//m; ag=(np.sign(Yk)*s==np.sign(Xk)); v=[ag[g==i].mean() for i in range(10)]
            if best is None or v[9]>best[0]: best=(v[9],sy,sx,s,k,v,[ag[(g==9)&(np.arange(m)//(5*r)==j)].mean() for j in range(6)])
    print('%-26s LOYAL %s, song %s, %s | by loudness'%(name,best[1],best[2],'upright' if best[3]>0 else 'upside down'),' '.join('%.3f'%q for q in best[5]),'| loudest tenth by 5 s',' '.join('%.3f'%q for q in best[6]),flush=True); return best
print('sides of LOYAL alike',np.corrcoef(L.T)[0,1].round(4),'| sides of the preview alike',np.corrcoef(pv.T)[0,1].round(3))
b=report('LOYAL',L,pv)
wavfile.write(W+'/pv.wav',r,pv.astype('f4')); ff(['-i',W+'/pv.wav','-ar','44100','-c:a','libmp3lame','-b:a','128k',W+'/pv.mp3']); q=dec(W+'/pv.mp3',rate=r)
v=np.load(U+'/fdr.npy').astype(float); v=v if v.ndim==1 else v.mean(-1); v=resample_poly(v,1,2)[:len(q)]; v=np.pad(v,(0,len(q)-len(v))); src={'left':q[:,0],'right':q[:,1],'sum':q.sum(1)/2}[b[2]]
for db in(None,-40,-30,-20,-10,0):
    x=src if db is None else src+v/v.std()*src.std()*10**(db/20); h=np.clip(x/x.std()*30,-1,1)*.95; t=np.arange(int(len(h)/r*SP*R))/(R*SP)*r; s=-h[np.minimum(t.astype(int),len(h)-1)]; s=np.stack([s,s],1); wavfile.write(W+'/pl.wav',R,s.astype('f4')); ff(['-i',W+'/pl.wav','-c:a','libvorbis','-b:a','128k',W+'/pl.ogg']); report('plant, '+('song alone' if db is None else f'voice {db} dB'),dec(W+'/pl.ogg'),pv)
