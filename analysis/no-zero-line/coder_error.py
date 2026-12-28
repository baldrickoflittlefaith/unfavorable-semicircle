"""coder_error.py FOLDER : added after the gate had failed. How far the coder shifts the sums of neighboring characters, in steps of a character, in the 16 smooth development texts, at the true rate and place."""
import sys; sys.dont_write_bytecode = True
import core,sounds,numpy as np,scipy.fft as sf
keep={}
orig=sounds.play
def play(v,r,h,sr,T=60):
    x=orig(v,r,h,sr,T); keep['v'],keep['x']=v,x; return x
sounds.play=play
for i in (0,1,2,3,4,5,6,7,8,9,10,11,16,17,18,19):
    x,sr,t,r=sounds.make('text',i,'dev',sys.argv[1]); vol=float(t.split('volume ')[1].split(',')[0]); v=keep['v']; a=keep['x']; n=min(len(a),len(x)); lag=0
    F=np.fft.irfft(np.fft.rfft(x[:n])*np.conj(np.fft.rfft(a[:n])),n); lag=int(np.argmax(F)); lag-=n*(lag>n//2)
    k=np.arange(100,int(60*r)-100); T=k/r*sr
    s=np.interp(T+lag,np.arange(len(x)),x); s0=np.interp(T,np.arange(n),a[:n])
    e=[np.std(core.sums((s-s0)[None],w))/vol*128 for w in core.W]; m=[np.std(core.sums((s0-v[k])[None],w))/vol*128 for w in core.W]
    print(i,t,'lag',lag,'| coder error',np.round(e,2),'| smear left',np.round(m,2),flush=True)
