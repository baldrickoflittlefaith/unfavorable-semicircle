#!/usr/bin/env python3
"""Look for the CAB sounds inside other videos: python3 -I 3_find_sources.py CAB.npz FOLDER...
Normalised cross-correlation at 4 kHz of a 1.5 s piece (loudest part) of each sound; also tried at 0.25, 0.5, 2 and 4 times speed."""
import sys,subprocess,hashlib,collections,numpy as np
from pathlib import Path
d=np.load(sys.argv[1]);o=d["off"];snd=d["snd"];n=d["n"]
h=[hashlib.md5(snd[o[i]:o[i+1]].tobytes()).hexdigest() for i in range(len(n))]
R=4000
def lp(x,q):  # decimate by FFT
    F=np.fft.rfft(x); m=int(len(x)/q); return np.fft.irfft(F[:m//2+1],m)
T=[]
for key,c in collections.Counter(h).most_common():
    i=h.index(key);a=snd[o[i]:o[i+1]].astype(float); e=np.convolve(np.abs(a),np.ones(24000),"valid")[::400]; j=int(e.argmax())*400
    T.append(a[j:j+24000])
def score(x,t):
    t=t-t.mean();N=1<<int(np.ceil(np.log2(len(x)+len(t))));r=np.fft.irfft(np.fft.rfft(x,N)*np.conj(np.fft.rfft(t,N)),N)[:len(x)-len(t)]
    p=np.concatenate([[0],np.cumsum(x*x)]);w=p[len(t):len(t)+len(r)]-p[:len(r)]; r=np.abs(r)/np.sqrt(np.maximum(w,p[-1]*1e-4)*(t@t)+1e-9);k=int(r.argmax());return r[k],k/R
rows=[]
for fo in sys.argv[2:]:
  for f in sorted(Path(fo).rglob("*")):
    if f.suffix.lower() not in(".webm",".mp4",".mkv",".wav",".m4a"):continue
    for ch in(0,1):
        x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-t","900","-i",str(f),"-map","0:a:0","-ac","2","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2)[:,ch].astype(float)
        if len(x)<R*3 or x.std()<1e-6: continue
        for k,t in enumerate(T):
            for sp in(1,.5,2,.25,4):
                u=lp(t,4*sp)
                if len(u)<len(x): r,at=score(x,u); rows.append((r,chr(65+k),sp,f.name,ch,round(at,2)))
rows.sort(reverse=True); print(len(rows),"tests")
for r in rows[:25]: print("%.3f"%r[0],*r[1:])
