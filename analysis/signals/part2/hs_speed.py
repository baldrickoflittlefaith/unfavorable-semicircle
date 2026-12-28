#!/usr/bin/env python3
"""Handshake at other speeds near the start or end of a file. python3 -I hs_speed.py DDR_DONE.mp4 SECONDS FILE...   First half, second half (as in hs_all.py) and first 0.28 s ("half 3") at speeds 0.2-5 in 0.5 % steps, 4 kHz, 100-1900 Hz scaled with speed, first and last SECONDS, both channels; best value per file."""
import sys,subprocess,numpy as np
R=8000
def rd(f,*o): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error",*o,"-i",f,"-map","0:a:0","-ar",str(R),"-ac","2","-f","s16le","-"],capture_output=True).stdout,np.int16).reshape(-1,2).astype(float)
def bp(x,a,b): F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); F[(f<a)|(f>b)]=0; return np.fft.irfft(F,len(x))
z=rd(sys.argv[1],"-t","2")[:,0]; H=[z[int(a*R):int(b*R)] for a,b in((.22,.72),(.72,1.19),(.20,.48))]; D=sys.argv[2]
for f in sys.argv[3:]:
    S=rd(f,"-t",D); E=rd(f,"-sseof","-"+D) if "MOTH" not in f else S[:0]; n=int(float(D)*R); best=(0,); N=1<<int(np.ceil(np.log2(n+5*R)))
    for part,Y in(("start",S),("end",E)):
        for ch in(0,1):
            y=Y[:,ch]
            if len(y)<R or y.std()<2: continue
            for s in np.exp(np.arange(np.log(.2),np.log(5),.005)):
                lo,hi=max(40,100*s),min(3900,1900*s); w=bp(y,lo,hi); W=np.fft.rfft(w,N); c=np.r_[0,np.cumsum(w*w)]
                for h in(0,1,2):
                    t=np.interp(np.arange(0,len(H[h]),s),np.arange(len(H[h])),H[h]); t=bp(t,lo,hi); m=len(t)
                    if m>=len(w): continue
                    r=np.fft.irfft(W*np.conj(np.fft.rfft(t,N)),N)[:len(w)-m+1]/np.sqrt((c[m:]-c[:-m]+c[-1]/len(w)*.02*m)*(t@t)); k=int(np.abs(r).argmax()); best=max(best,(round(abs(float(r[k])),3),part,ch,"speed %.3f"%s,"half %d"%(h+1),"at %.2f s"%(k/R)))
    print(f.rsplit("/",1)[-1][:24],best,flush=True)
