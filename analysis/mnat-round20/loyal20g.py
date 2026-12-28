"""loyal20g.py REPO WORK TUNES grid|rest : the rival in 4f: is what disagrees in LOYAL the song's own distortion, or a second copy of the song?"""
import sys,itertools,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
exec(open(__file__.replace('20g','20b')).read().split("print('sides of LOYAL")[0]); import up20
s_=open(__file__.replace('20g','20c')).read(); exec(s_[s_.index('def fir'):s_.index('def judge')]); a_=open(__file__.replace('20g','20f')).read(); exec(a_[a_.index('def bal'):a_.index('\np,y,b1,te')])
def align(L):
    y=fast(L)[:,0]; X=pv.sum(1); k,s=lag(y-y.mean(),X); a=max(0,-k); n=min(len(X)-a,len(y)-k-a); return s*y[k+a:k+a+n],X[a:a+n]/X.std(),n
if sys.argv[4]=='grid':
    y,x,n=align(L); sec=(np.arange(n)//r)%2; ed=np.arange(n)%r; tr=(sec==0)&(ed>1200); te=(sec==1)&(ed>1200)&(ed<r-1200); g=np.linspace(-3,3,61); res=[]
    F=[('none',lambda z:z)]+[(f'high-pass {f}',lambda z,q=butter(1,f,btype='high',fs=r,output='sos'):sosfilt(q,z)) for f in(50,150,400,800,1500)]+[(f'treble +{d} dB from {f}',lambda z,q=butter(1,f,btype='high',fs=r,output='sos'),c=10**(d/20)-1:z+c*sosfilt(q,z)) for d in(6,12,18) for f in(500,1000,2000)]
    q=te|tr; sub=np.arange(n)%3==0
    for G,sh in itertools.product((None,.5,1,2,5,30),(-1,-.5,0,.5,1)):
        if G is None and sh: continue
        u=x if G is None else np.clip((x+sh)*G,-1,1)
        for nm,f in F:
            p=f(u); p=(p-p.mean())/p.std(); v=[bal(p,y,tr&sub,b) for b in g]; b=g[int(np.argmax(v))]; res.append((max(v),bal(p,y,te,b),G,sh,nm,b))
    res.sort(key=lambda t:-t[0]); print('two overloads, best on even seconds (then judged on odd):'); [print('  %.3f -> %.3f gain %s shift %s, %s, border %.1f'%t) for t in res[:4]]
    sys.exit()
def rest(name,L):
    p,y,b,te,h,n=judge(name,L); e=(p>b)!=(y>0); m=2*n//r; z=np.array([e[i*r//2:(i+1)*r//2].mean() for i in range(m)]); X=pv.sum(1)[:n]; l=np.array([X[i*r//2:(i+1)*r//2].std() for i in range(m)]); print('   disagreement against the loudness of the song: %+.2f'%np.corrcoef(z,l)[0,1])
    c=y-y.mean(); c-=p*(p@c)/(p@p); G=up20.feat(pv.sum(1)); T=up20.feat(c); H=len(T)//2; sp=1.04**np.arange(-18,19)
    for nm,t in(('first half',T[:H][20:-20]),('second half',T[H:][20:-20])): up20.say('   rest, '+nm,up20.search(t,G,sp))
up20.HOP=up20.HOP; rest('LOYAL',L)
from scipy.interpolate import interp1d
v=np.load(U+'/fdr.npy').astype(float); v=v if v.ndim==1 else v.mean(-1); v=np.resize(resample_poly(v,1,2),len(pv)); m=pv.sum(1); m=m/m.std(); no=np.random.default_rng(7).normal(size=len(pv)); H_=.83; Z=np.zeros((20*R,2))
wavfile.write(W+'/cp.wav',r,(m/np.abs(m).max()).astype('f4')); subprocess.run(['rubberband','-q','-p','-3.9',W+'/cp.wav',W+'/cq.wav'],stdin=subprocess.DEVNULL,capture_output=True); cp=np.resize(wavfile.read(W+'/cq.wav')[1].astype(float),len(m))
for nm,u in(('voice',v),('noise',no),('copy at 0.80 of the pitch',cp)):
    xx=m+u/u.std(); hh=np.where(xx>np.quantile(xx,1-H_),.7,-.7); t=np.arange(int(len(hh)/r*SP*R))/(R*SP)*r; s=-hh[np.minimum(t.astype(int),len(hh)-1)]; wavfile.write(W+'/pg.wav',R,np.stack([s,s],1).astype('f4')); ff(['-i',W+'/pg.wav','-c:a','libvorbis','-b:a','128k',W+'/pg.ogg']); rest('plant '+nm+' +0 dB',np.vstack([Z,dec(W+'/pg.ogg'),Z]))
