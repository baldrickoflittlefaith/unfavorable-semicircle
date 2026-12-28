"""python handshake.py > handshake.txt : the end of the first tone recording against ZUFCHO, below and above 950 Hz"""
from lib import *; S=8820
x=recording("early"); L=int(1.5*S)
for lo,hi in ((40,950),(900,2400)):
    def bp(u): F=rfft(u); f=np.arange(len(F))*S/len(u); F[(f<lo)|(f>hi)]=0; return irfft(F,len(u))
    X=bp(x); 
    for c in (0,1):
        z=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",P+"one-offs/second-channel/ZUFCHO-VVUJIxHRHUU.webm","-af","pan=mono|c0=c%d"%c,"-ar",str(S),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float); Z=bp(np.pad(z,S)); m=next_fast_len(len(Z)+L); e=np.cumsum(np.r_[0.,Z**2]); e=np.sqrt(np.maximum(e[L:]-e[:-L],1e-2*e[-1])); o=[];b=[]
        for t in np.arange(172,195,.25):
            p=X[int(t*S):int(t*S)+L]
            if len(p)<L: break
            p=p/np.linalg.norm(p); s=np.abs(irfft(rfft(Z,m)*rfft(p,m).conj(),m)[:len(e)]/e); o.append((s.max(),t,s.argmax()/S-1)); b.append(np.abs(irfft(rfft(Z,m)*rfft(p[::-1],m).conj(),m)[:len(e)]/e).max())
        print("%d to %d Hz, side %d: best %.2f (piece at %.2f s, in ZUFCHO at %.2f s), backwards %.2f"%(lo,hi,c,*max(o),max(b)))
