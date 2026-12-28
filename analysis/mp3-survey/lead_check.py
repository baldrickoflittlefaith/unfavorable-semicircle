# A different method from grid.c: encode the sound as an MP3 again from each of 576 starting samples, and measure what each loses.
# If it was an MP3 before, the starting sample that lines up with the old blocks should stand out.
# Run from the project folder: python -B analysis/mp3-survey/lead_check.py WORK > analysis/mp3-survey/lead_check.txt
import numpy as np, subprocess, glob, sys, os
from concurrent.futures import ThreadPoolExecutor as TP
W=sys.argv[1]; SR=44100; run=lambda c,b=None:subprocess.run(c,input=b,capture_output=True).stdout
def find(k): r=[p for d in ("one-offs","series","archive-org") for p in glob.glob(d+"/**/*"+k,recursive=True)]; return r[0] if r else None
def loss(x,k,br):
    y=x[k:k+SR*10]; f=f"{W}/{os.getpid()}-{br}-{k}.mp3"
    run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libmp3lame","-b:a",br,"-threads","1",f],y.tobytes())
    z=np.frombuffer(run(["ffmpeg","-v","error","-i",f,"-f","f32le","-"]),"<f4"); os.remove(f); n=min(len(y),len(z)); d=(y[:n]-z[:n])[5000:-5000]; q=y[:n][5000:-5000]
    D=np.abs(np.fft.rfft(d))**2; Q=np.abs(np.fft.rfft(q))**2; f=np.fft.rfftfreq(len(d),1/SR); return [10*np.log10(D[(f>=a)&(f<b)].sum()/Q[(f>=a)&(f<b)].sum()) for a,b in ((0,20000),(3700,14000))]
for name,pat,ss in (("RETIO","RETIO-80pIrtSdFsU.webm",60),("REDLOC","REDLOC-xYmtkMeqjxk.webm",60),("LONE","LONE-k_HC_6gdnxk.webm",20),("HARVEST","HARVEST-Zi0Xvn2AeFc.*",3000),("HOLDOUT","HOLDOUT.webm",600),("RATE","RATE.webm",60)):
    p=find(pat)
    if not p: print(name,"no file"); continue
    x=np.frombuffer(run(["ffmpeg","-v","error","-ss",str(ss),"-t","11","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"]),"<f4")
    if np.sqrt(np.mean(x**2))<1e-5: print(name,"silent there"); continue
    for br in ("64k","128k"):
        with TP(6) as t: v=np.array(list(t.map(lambda k:loss(x,k,br),range(576))))
        for c,b in enumerate(("all","3.7-14 kHz")):
            u=v[:,c]; m=np.median(u); s=1.4826*np.median(abs(u-m)); o=np.argsort(u); print(f"{name:8} {br:4} {b:10} usual loss {m:6.2f} dB; best start {o[0]:3d}, {(m-u[o[0]])/s:5.1f} spreads better; second {o[1]:3d}, {(m-u[o[1]])/s:5.1f}   {os.path.basename(p)} from {ss} s",flush=True)
