"""own.py WORK make|check : the whole undoing tried on our own stretched ordinary sounds, where the original is known. Controls only.
make: a speech, a voice and tunes, stretched 4.23 and 14.89 times by make.py's soundtouch, made far too loud, saved as AAC. Then path.py WORK own4 / own15. check: put back and compare with the original."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../stretching'); sys.dont_write_bytecode=True
import numpy as np; W=sys.argv[1]; SR=44100; J={'own4':4.2303,'own15':14.8907}
src=lambda n: np.concatenate([np.load(f'{W}/{q}.npy') for q in ('fdr','greensleeves','robotvoice')])[:(100 if n=='own4' else 30)*SR].astype(float)
if sys.argv[2]=='make':
    from make import soundtouch,codec; from undo import follow
    for n,s in J.items(): y=codec(np.clip(soundtouch(src(n),s)*6,-.9,.9),'aac',W); p,R,w,b=follow(y.astype(float),5160); np.savez(f'{W}/raw_{n}.npz',x=y,p=p,R=R); print(n,len(y)/SR,'s, joins at',p,flush=True)
else:
    from build import put; from scipy.fft import rfft,irfft
    for n,s in J.items():
        z=np.load(f'{W}/path_{n}.npz'); pos=z['pos']-z['pos'].min(); r,_=put(np.load(f'{W}/raw_{n}.npz')['x'].astype(float),int(z['p']),pos,range(len(pos))); o=np.clip(src(n)*6,-.9,.9); c=[];sh=[]
        for t in range(0,len(r)//SR-1): q=r[t*SR:(t+1)*SR]; lo=max(0,t*SR-3000); h=o[lo:lo+SR+8000]; N=1<<17; k=irfft(np.conj(rfft(q,N))*rfft(h,N),N)[:len(h)-SR+1]; e=np.r_[0,np.cumsum(h*h)]; k=k/np.sqrt((e[SR:]-e[:-SR])*(q@q)+1e-9) if len(k)>0 else np.zeros(1); i=int(k.argmax()); c.append(k[i]); sh.append(lo+i-t*SR)
        c=np.array(c); sh=np.array(sh); m=np.median(sh); print(n,'restored %.1f s; against the original, 1 s blocks: middle %.3f, 0.8 or more %.3f; at the right place within 5 samples %.3f'%(len(r)/SR,np.median(c),(c>=.8).mean(),(abs(sh-m)<=5).mean()))
