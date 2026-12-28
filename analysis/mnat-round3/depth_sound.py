"""DEPTH's 100 pieces in their order: measures along the circle.  Use: python3 -B depth_sound.py CIRCLE.npy > depth_sound.txt"""
import sys,subprocess,numpy as np; q=np.load(sys.argv[1]).astype(int); at=q[:100]; o=np.argsort(at); R=44100
def snd(k): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f"analysis/depth/sounds/{k+1:03d}.flac","-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)
S=[snd(k) for k in range(100)]; print("samples",sorted(set(len(s) for s in S)))
def feat(s):
    out=[]
    for x in (s[:,0],s[:,1]):
        n=4096; w=np.hanning(n); F=np.abs(np.fft.rfft(np.stack([x[i:i+n]*w for i in range(0,len(x)-n,1024)]),axis=1))**2; f=np.fft.rfftfreq(n,1/R); b=[(20,80),(80,150),(150,300),(300,1000),(1000,3000),(3000,8000),(8000,15000)]
        L=np.array([10*np.log10(F[:,(f>=a)&(f<c)].mean(1)+1e-12) for a,c in b]); out+=np.percentile(L,20,axis=1).tolist()+[np.percentile(L[3],95)]
    return out
F=np.array([feat(S[k]) for k in o]); print("place piece | quiet level (dB) left: 20-80 80-150 150-300 300-1k 1-3k 3-8k 8-15k, loud 300-1k | right the same")
for i,k in enumerate(o): print(f"{i:3d} {k+1:3d} | "+" ".join(f"{x:6.1f}" for x in F[i]))
np.save(sys.argv[2],F)
