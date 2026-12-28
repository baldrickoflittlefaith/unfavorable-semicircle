"""DEPTH's files 0 to 100 joined in the order of their numbers, silence included.  Use: python3 -B depth_join_final.py P101.npy OUTFOLDER > depth_join_final.txt"""
import sys,subprocess,wave; import numpy as np; from scipy.signal import fftconvolve
p=np.load(sys.argv[1]); o=np.argsort(p); R=44100; N=int(2.252*R); step=int(round(2.302*R)); rng=np.random.default_rng(0)
def snd(k):
    x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f"analysis/depth/sounds/{k+1:03d}.flac","-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32); n=R//200; e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1)); z=np.flatnonzero(e[:36]<.0012); a=(z[-1]+1)*n if len(z) else 0; return x[a:a+N]
S={k:snd(k) for k in range(100)}; J=np.zeros(step*101,np.float32)
for i,k in enumerate(o):
    if k<100: J[i*step:i*step+len(S[k])]=S[k]
def env(x): n=int(.02*R); e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1)); return np.log(e+3e-3)
def peak(ks):
    E=[env(np.pad(S[k],(0,step-len(S[k])))) for k in ks]; m=np.mean(E,0); e=np.concatenate([a-m for a in E]); a=fftconvolve(e,e[::-1])[len(e)-1:]/(e**2).sum(); t=np.arange(len(a))*.02; w=(t>.8)&(t<30); i=int(np.argmax(np.where(w,a,-9))); return float(a[i]),float(t[i])
q=[k for k in o if k<100][11:]; print("files 12 to 100: loudness repeats best after (likeness, seconds)",tuple(round(v,3) for v in peak(q))); r=sorted((peak(rng.permutation(q))[0] for _ in range(200)),reverse=True); print("the same in 200 random orders: highest",round(r[0],3),"middle",round(r[100],3))
with wave.open(sys.argv[2]+"/d.wav","wb") as w: w.setparams((1,2,R,0,"NONE","")); w.writeframes((np.clip(J/np.abs(J).max()*.9,-1,1)*32767).astype("<i2").tobytes())
subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",sys.argv[2]+"/d.wav","-map_metadata","-1","-b:a","96k","analysis/mnat-round3/DEPTH-files-in-order.mp3"]); print("joined length (s)",round(len(J)/R,1),"; silence from",round(11*2.302,1),"to",round(12*2.302,1))
print("file: piece",[(i,"silence" if k==100 else int(k)+1) for i,k in enumerate(o)])
