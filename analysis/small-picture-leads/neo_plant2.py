"""Question 2: eight distorted copies of NEO.  python -B neo_plant2.py WORK    writes WORK/plant-*.ogg and WORK/plants.tsv"""
import sys,subprocess,numpy as np
W=sys.argv[1]; SR=48000; rng=np.random.default_rng(41); O="one-offs/second-channel/"
def read(f,*a): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error",*a,"-i",f,"-map","0:a:0","-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)
def tempo(x,q):
    "q times as long, pitch kept"
    f=[]; r=1/q
    while r<.5: f.append("atempo=0.5"); r/=.5
    while r>2: f.append("atempo=2"); r/=2
    f.append("atempo=%.6f"%r); return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af",",".join(f),"-f","f32le","-"],input=x.astype("<f4").tobytes(),stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)
def tape(x,q): n=int(len(x)*q); t=np.arange(n)/q; return np.stack([np.interp(t,np.arange(len(x)),np.convolve(x[:,c],np.hanning(2*int(np.ceil(1/q))+1)/np.hanning(2*int(np.ceil(1/q))+1).sum(),"same") if q<1 else x[:,c]) for c in (0,1)],1)
N=read("analysis/unstretched/neo-restored-whole.mp3"); hosts=[O+"RETIO-80pIrtSdFsU.webm","one-offs/ot-channel/♐♐CULLET.mp4",O+"♐BRING-XmpxptOVfi4.webm",O+"♐LANYARD-s-H9-8YWU9c.mp4",O+"♐DIAGONAL-9m3XuGbURi4.webm",O+"REDLOC-xYmtkMeqjxk.webm"]
from scipy.signal import butter,sosfilt
t=open(W+"/plants.tsv","w"); i=0
for q in (.4,.657,1.3,2.5):
    for kind in ("cut","cut+band+noise"):
        y=tape(N,q); y=np.clip(y/np.sqrt((y**2).mean())*10*.2,-1,1)
        if kind!="cut": y=sosfilt(butter(4,(150,2500),"band",fs=SR,output="sos"),y,axis=0); y=y+rng.normal(0,np.sqrt((y**2).mean())*10**-.5,y.shape)
        o=np.zeros((len(y)+SR*40,2)); o[SR*20:SR*20+len(y)]=y*.5; f="%s/plant-%02d.ogg"%(W,i); subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-c:a","libvorbis","-b:a","96k",f],input=o.astype("<f4").tobytes()); t.write("plant%02d\t%.1f\t2\t0\t%s\t%s tape forward %s at 20.0 s\n"%(i,len(o)/SR,f,q,kind)); i+=1
