"""Are the five copies one sound, and what does DELOCK do around the empty places of the grid?   python -B step0.py XALL TMP"""
import sys, csv, glob, subprocess, hashlib, numpy as np, os
H=os.path.dirname(os.path.abspath(__file__)); P=H+"/../.."; X,T=sys.argv[1:3]; SR=44100
dec=lambda p:np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",p,"-map","0:a:0","-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2)
pk=lambda p:hashlib.md5(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-map","0:a:0","-c","copy","-f","adts","-"],capture_output=True).stdout).hexdigest()
v=[r for r in csv.DictReader(open(P+"/analysis/videos.csv")) if r["series"]=="unnamed" and r["season"]=="20"]; clips={}
for n,r in enumerate(v):
    h=r["audio_md5"][:8]; f=glob.glob(X+"/*/*"+r["youtube_id"]+"*")[0]; a=dec(f)
    if h in clips and h=="cd022736": print("copy differs by",np.abs(a-clips[h]).max())
    clips.setdefault(h,a)
    if h=="cd022736": print(n+1,"of",len(v),r["title"],r["time_utc_epoch"],"samples",len(a),"packets",pk(f))
D=dec(glob.glob(P+"/one-offs/first-channel/*DELOCK-N*")[0]); np.savez(T+"/clips.npz",**clips); np.save(T+"/D.npy",D); print("clips",len(clips),"DELOCK s",len(D)/SR)
def desc(a):
    m=a.mean(1); s=(a[:,0]-a[:,1])/2; f=np.fft.rfftfreq(len(m),1/SR); p=np.abs(np.fft.rfft(m))**2; c=np.cumsum(p)/p.sum()
    b=[10*np.log10(p[(f>=lo)&(f<hi)].sum()/p.sum()+1e-12) for lo,hi in((0,60),(60,400),(400,1500),(1500,6000),(6000,22050))]
    return "rms %.4f peak %.3f dc %+.4f side/mid %.1f dB  median Hz %.0f 95%% %.0f  bands dB "%(m.std(),np.abs(a).max(),m.mean(),20*np.log10((s.std()+1e-9)/(m.std()+1e-9)),f[np.searchsorted(c,.5)],f[np.searchsorted(c,.95)])+" ".join("%.1f"%x for x in b)
for h in sorted(clips): print(h,desc(clips[h]))
print("DELOCK, per second from 100: rms of sum, dB of side"); m=D.mean(1); s=(D[:,0]-D[:,1])/2
for t in range(100,173): print(t,desc(D[t*SR:(t+1)*SR]))
