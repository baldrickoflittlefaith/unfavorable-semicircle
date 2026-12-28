"""voice20.py WORK TUNES SILERO : does GEN, shortened, sound like speech to a detector? Marks 2 in CHECKS.txt"""
import sys,os,subprocess,numpy as np; sys.path.insert(0,'../mnat-round17')
from common17 import Vad
from scipy.io import wavfile
from scipy.signal import resample_poly
from course import made,B,H,R
W,U,V=sys.argv[1:4]; v=Vad(V); r=16000; FS=(4,6,8,12,16,24,32,48); rng=np.random.default_rng(22)
def short(x,F,N=512,S=192):
    h=N//2; w=np.hanning(N+1)[:N]; n=int((len(x)-N-S-h)/(F*h)); y=np.zeros(n*h+N); prev=None
    for i in range(n):
        a=int(i*F*h)
        if prev is None: k=0
        else:
            q=x[max(a-S,0):a+S+h]; c=np.correlate(q,prev,'valid'); e=np.sqrt(np.convolve(q*q,np.ones(h),'valid')+1e-9); a=max(a-S,0)+int(np.argmax(c/e[:len(c)]))
        y[i*h:i*h+N]+=x[a:a+N]*w; prev=x[a+h:a+h+h]
    return y
def share(x,F):
    y=short(x,F); p=v(y); p=np.array(p[0] if isinstance(p,tuple) else p); return float((p>.5).mean()) if p.ndim else float(p)
def low(x,f):
    X=np.fft.rfft(x); X[np.fft.rfftfreq(len(x),1/r)>f]=0; return np.fft.irfft(X,len(x))
def over(x,pre=None):
    if pre: x=low(x,pre)
    return low(np.clip(x/x.std()*2,-1.5,1.5),2200)
def longer(n,F,sec=600):
    x=np.load(f'{U}/{n}.npy').astype(float); x=x if x.ndim==1 else x.mean(-1); x=resample_poly(x,160,441)[:int(sec/F*r)]; wavfile.write(W+'/a.wav',r,(x/np.abs(x).max()).astype('f4'))
    subprocess.run(['rubberband','-q','-t',str(F),W+'/a.wav',W+'/b.wav'],check=True,stdin=subprocess.DEVNULL); q,y=wavfile.read(W+'/b.wav'); return y.astype(float)
def row(n,x): s=[share(x,F) for F in FS]; print('%-34s'%n,' '.join('%.2f'%a for a in s),flush=True); return s
print('%-34s'%'shortened by',' '.join('%4d'%F for F in FS))
for n in('fdr','alsavoice','saints','joy','greensleeves'):
    for F in(12,24):
        y=longer(n,F)
        for pre in(None,250): row(f'{n} x{F}'+(' cut 250' if pre else ''),over(y,pre))
for i in range(2): x,_=made(rng,600); row('made glide',resample_poly(x,640,441))
C=np.load(W+'/course.npy')[0]; T=1000; f=45*2**(C[:int((T+3)*R/H)]/B); f=np.where(f<60,f*2,f); q=np.interp(np.arange(T*R),np.arange(len(f))*H+1024,f); x,_=made(rng,T,q); row("tone with GEN's own course",resample_poly(x,640,441))
_,g=wavfile.read(W+'/gen.wav')
for s in(0,1):
    for a,b in((0,1000),(1000,2190)): row(f'GEN side {s}, {a} to {b} s',resample_poly(g[a*R:b*R,s].astype(float),640,441))
