"""loyal20.py REPO WORK TUNES : is LOYAL the recording of Apple's 30-second preview? One-second pieces of the wave, each sought in all of LOYAL. Marks 4 in CHECKS.txt"""
import sys,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
P,W,U=sys.argv[1:4]; SP=12.10595; r=6000; band=butter(4,(100,1500),btype='band',fs=r,output='sos')
def dec(f,rate): return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f,'-map','0:a:0','-ac','2','-ar',str(rate),'-f','f32le','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout,'<f4').reshape(-1,2).mean(1).astype(float)
L0=dec(P+'/one-offs/ot-channel/LOYAL.webm',2000)
def fast(sp): t=np.arange(int(len(L0)/2000/sp*r))/r*sp*2000; return sosfiltfilt(band,np.interp(t,np.arange(len(L0)),L0))
def seek(ref,L,n0=None):
    n=r; N=len(L); F=np.fft.rfft(L,2**int(np.ceil(np.log2(N+n)))); m=2*(F.shape[0]-1); E=np.sqrt(np.convolve(L*L,np.ones(n),'valid'))+1e-9; o=[]
    for i in range(0,len(ref)-n+1,n):
        q=ref[i:i+n]; c=np.fft.irfft(F*np.conj(np.fft.rfft(q,m)),m)[:N-n+1]/(E*np.sqrt((q*q).sum())+1e-9); k=int(np.abs(c).argmax()); o.append((i/r,k/r,c[k]))
    return np.array(o)
def judge(name,o):
    d=o[:,1]-o[:,0]; best=max(d,key=lambda v:(np.abs(d-v)<.005).sum()); ok=np.abs(d-best)<.005
    print('%-42s'%name,'pieces at one distance %2d of %d'%(ok.sum(),len(o)),'| distance %.4f s'%np.median(d[ok]),'| likeness there, middle %+.3f'%np.median(o[ok,2]),'| of all pieces, highest %.3f'%np.abs(o[:,2]).max(),flush=True); return best,ok
prev=dec(P+'/sources/reference-files/itunes/fairy-tail-theme-preview.m4a',r); ref=sosfiltfilt(band,prev); L=fast(SP); print('LOYAL at its first speed %.3f s, preview %.2f s'%(len(L)/r,len(ref)/r))
o=seek(ref,L); b,ok=judge('preview',o); print('  places by piece:',' '.join('%.3f%s'%(a,'' if k else '*') for a,k in zip(o[:,1]-o[:,0],ok)))
judge('preview backwards',seek(ref[::-1],L))
for e in(.97,.99,1.01,1.03): judge(f'LOYAL at {e} of the speed',seek(ref,fast(SP*e)))
T={}
for n in('saints','joy','greensleeves'):
    x=np.load(f'{U}/{n}.npy').astype(float); x=x if x.ndim==1 else x.mean(-1); x=resample_poly(x,20,147)[:30*r]; T[n]=sosfiltfilt(band,x); judge(n,seek(T[n],L))
x=dec(W+'/riv/joy.wav',r)[:30*r]; h=np.clip(x/x.std()*6,-1,1); t=np.arange(int(len(h)*SP*2000/r))/(SP*2000)*r; s=np.interp(t,np.arange(len(h)),h); s=np.concatenate([np.random.default_rng(1).normal(0,.5,200000).clip(-1,1),s,np.zeros(20000)]); keep=L0; L0=s; judge('PLANT: joy, as slow and harsh',seek(T['joy'],fast(SP))); L0=keep
# sharper: the speed from the music, the share of the preview explained, sudden shifts inside
f=[(e,np.median(np.abs(seek(ref,fast(SP*(1+e)))[:,2]))) for e in(-3e-4,-1e-4,0,1e-4,3e-4)]; print('likeness against speed:',' '.join('%+.0e:%.3f'%q for q in f))
d=(o[:,1]-o[:,0])[ok]; t=o[:,0][ok]; a,c=np.polyfit(t,d,1); print('drift over the preview: %.2f ms in 30 s; largest departure from the line %.2f ms'%(a*30e3,np.abs(d-a*t-c).max()*1e3)); print('place in LOYAL: %.2f to %.2f s of the video'%(b*SP,(b+30)*SP))
