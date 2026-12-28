"""second_check.py : second program for test B of CHECKS.txt. Run from the project folder: OMP_NUM_THREADS=1 nice PYTHON -B analysis/hull-page/v2/second_check.py  (numpy, scipy, ffmpeg)
No clock, no threshold: only the energy of the wave in windows of 6 bytes. The speed is left free. Prints likenesses and places only.
MARK, written before the run: at a speed within 0.2% of 1,829.7 bytes a second, each third of the second piece has its best place at one common offset (within 12 bytes), and at least 2 times the next place."""
import glob, pickle, subprocess, numpy as np
from scipy.ndimage import uniform_filter1d as U
FS=44100; f=glob.glob("one-offs/second-channel/*HULL*.webm")[0]
x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-af","pan=mono|c0=c0","-ar",str(FS),"-f","f32le","-"],capture_output=True,check=True).stdout,"<f4").astype(float)
D=pickle.load(open("analysis/season15/inputs/noise.pkl","rb"))
def noise(k): a=[v for m,v in D.items() if m.startswith(k)][0]["a"].astype(float)[1600:]; return a.reshape(-1) if k=="8f9439bb" else a[:,0]
def env(v,w): m=U(v,w); return np.sqrt(np.maximum(U(v*v,w)-m*m,0))
def slide(s,t):
    n=1<<int(np.ceil(np.log2(len(s)+len(t)))); t=t-t.mean(); L=len(t); c=np.fft.irfft(np.fft.rfft(s,n)*np.fft.rfft(t,n).conj(),n)[:len(s)-L+1]; a=np.r_[0,np.cumsum(s)]; q=np.r_[0,np.cumsum(s*s)]
    return c/np.sqrt(np.maximum((q[L:]-q[:-L])-(a[L:]-a[:-L])**2/L,1e-9)*(t@t))
E6=env(x,int(6*FS/1829.7)); K={"150399":"fa8ce465","809259":"8f9439bb","176309":"d66ea459","990284":"d23dbbbe","719594":"ff765913"}
for name,(a,b) in {"second piece":(15.95,20.30),"first piece":(1.,12.)}.items():
    for c,k in K.items():
        s=env(np.maximum(noise(k),-.17) if c=="150399" else noise(k),6); best=None
        for R in np.arange(1800,1861,.6):
            t=np.interp((a+np.arange(int((b-a)*R))/R)*FS,np.arange(len(E6)),E6); r=slide(s,t); i=int(r.argmax())
            if best is None or r[i]>best[0]: far=np.r_[r[:max(0,i-200)],r[i+201:]].max(); best=(r[i],far,i,R,t)
        t=best[4]; q=len(t)//3; th=[]
        for j in range(3): r=slide(s,t[j*q:(j+1)*q]); i=int(r.argmax()); th.append((i-j*q,round(float(r[i]/np.r_[r[:max(0,i-200)],r[i+201:]].max()),1)))
        print("%-13s %s best %.3f next %.3f at %d, speed %.1f | thirds (offset, times the next): %s"%(name,c,best[0],best[1],best[2],best[3],th))
