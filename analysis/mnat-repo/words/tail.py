"""CLEAN, right channel: where the main text starts, where it ends, and the short loop behind it.
The grid of the main text (147 samples a character) is fixed from its known loop; the grid of the last loop is
tried at every rate; the end of the sound (silence) and the end of the main text give its phase.
Use: python3 tail.py CLEAN_0_rar.mp4"""
import subprocess,sys,resource,numpy as np
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
p=sys.argv[1]
x=128+128*np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",p,"-t","999","-vn","-ar","44100","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,2)[:,1].astype(float)
def at(t):
    t=np.asarray(t,float); i=np.clip(t.astype(int),0,len(x)-2); g=t-i; return x[i]*(1-g)+x[i+1]*g
W="stabilitory...hold..."; s=np.array([ord(c) for c in W],float); s2=s+np.roll(s,-1)
def miss(t,k): v=at(t+147*np.arange(k*21+1)); d=v[:-1]+v[1:]; return np.sqrt(np.mean((d-np.tile(s2,k))**2))
# start: the first s, near the end of the list
c=min((miss(t,20),t) for t in np.arange(31000,31000+3087,.5)); S0=c[1]; print("main text: first full round starts at %.1f (%.4f s), miss of pair sums %.3f"%(S0,S0/44100,c[0]))
print("  that is %.3f list characters after the start of the list at 20134.5 (0 to Z with line ends: 129)"%((S0-20134.5)/88.2))
# end
T=S0+147*np.arange(299200); T=T[T<len(x)-2]; v=at(T); i0=np.searchsorted(T,997.45*44100)
print("last characters of the main text, by pairs:"); print("  first place %d: "%i0,v[i0:i0+30].round(1))
e=np.flatnonzero(np.abs(x-128)>3)[-1]; print("last sample more than 3 from silence: %d (%.4f s)"%(e,e/44100))
q=x[int(997.68*44100):int(997.96*44100)]; n=len(q); w=np.hanning(n); f=np.arange(60,520,.02); t=np.arange(n)/44100
A=np.abs(np.exp(-2j*np.pi*f[:,None]*t[None,::8])@((q-q.mean())*w)[::8])/w[::8].sum()*2; pk=[i for i in range(1,len(A)-1) if A[i]>A[i-1] and A[i]>A[i+1] and A[i]>.02]
print("tones of the last loop (Hz, height):",[(round(float(f[i]),2),round(float(A[i]),3)) for i in pk],"mean %.2f"%np.average(q,weights=w))
