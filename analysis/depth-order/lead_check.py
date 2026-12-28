# Written separately: is the end of 574016 the start of DEPTH's sound 1?   python -B lead_check.py > lead_check.txt
import numpy as np,subprocess
from scipy.signal import fftconvolve
def pcm(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","8000","-f","f32le","-"],capture_output=True).stdout,"f4")
x=pcm("archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/♐574016.mp4"); e=np.flatnonzero(abs(x)>.002).max(); t=x[int(20.86*8000):e-160]; t=t-t.mean(); R=[]
for k in range(1,101):
    s=pcm("analysis/depth/sounds/%03d.flac"%k)[:int(.8*8000)]; r=fftconvolve(s,t[::-1],"valid"); c=np.r_[0,np.cumsum(s.astype(float)**2)]; n=len(t); R.append((float((r/np.sqrt((c[n:]-c[:-n])*(t@t)+1e-9)).max()),k))
R.sort(reverse=True); print("sound stops at %.2f s; piece of %.2f s; best sounds:"%(e/8000,len(t)/8000),[(round(a,3),k) for a,k in R[:4]])
