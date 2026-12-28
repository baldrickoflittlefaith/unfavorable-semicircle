# Written separately from the agent's scripts.  usage: python lead_check.py > lead_check.txt    needs scipy, ffmpeg
import numpy as np,subprocess
from PIL import Image
from scipy.signal import fftconvolve
t=np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")).astype(int); h=np.fromfile("viewer/composites/one-offs/harvest.rgb","u1")[:750*172*3].reshape(172,750,3).astype(int)
ok=t[...,3]>0; print("DEPTH",t.shape,"pixels",ok.sum())
for off in range(15):
    e=np.abs(h[:,np.arange(750)%15!=off]-t[...,:3]).max(2)[ok]
    if off in(6,7,8) or (e<=12).mean()>.9: print("  leave out every 15th column from",off,": within 12 levels %.4f, worst %d"%((e<=12).mean(),e.max()))
def pcm(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","8000","-f","f32le","-"],capture_output=True).stdout,"f4")
x=pcm("archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/♐574016.mp4"); cs=np.r_[0,np.cumsum(x.astype(float))]; c2=np.r_[0,np.cumsum(x.astype(float)**2)]; R=[]
for k in range(1,101):
    s=pcm("analysis/depth/sounds/%03d.flac"%k)[1600:16000]; s=s-s.mean(); n=len(s); r=fftconvolve(x,s[::-1],"valid"); v=(c2[n:]-c2[:-n])-(cs[n:]-cs[:-n])**2/n; q=r/np.sqrt(np.maximum(v,1e-9)*(s@s)+1e-12); i=int(q.argmax()); R.append((float(q[i]),k,round(i/8000-.2,2)))
R.sort(reverse=True); print("574016 is %.1f s. Best sounds (match, sound, start s):"%(len(x)/8000),sorted([(round(a,3),k,p) for a,k,p in R[:9]],key=lambda z:z[2])); print("   tenth best:",R[9])
