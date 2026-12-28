#!/usr/bin/env python3
"""Is HARVEST's repeated passage used in other videos? python3 -I passage_find.py harvest_avg_average.wav FILE...
Three 1.5 s pieces (6, 14 and 22 s into the 35 s average) against every place in each file, 4 kHz, 60-1900 Hz, L and R, normal speed. A copy has the three pieces 8 s apart."""
import sys,subprocess,numpy as np
R=4000; N=1<<18; m=int(1.5*R)
def rd(f): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:a:0","-ar",str(R),"-ac","2","-f","s16le","-"],capture_output=True).stdout,np.int16).reshape(-1,2)
def bp(x): F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); F[(f<60)|(f>1900)]=0; return np.fft.irfft(F,len(x))
q=bp(rd(sys.argv[1])[:,0].astype(float)); T=[q[int(a*R):int(a*R)+m] for a in(6,14,22)]; U=[np.conj(np.fft.rfft(t/np.sqrt(t@t),N)) for t in T]
for f in sys.argv[2:]:
    X=rd(f)
    for c in((0,) if len(X)==0 or np.array_equal(X[:200000,0],X[:200000,1]) else (0,1)):
        B=[(0,0)]*3
        for s in range(0,len(X),N-m):
            y=X[s:s+N,c].astype(float)
            if len(y)<=m or y.std()<1: continue
            y=bp(y); Y=np.fft.rfft(y,N); e=np.r_[0,np.cumsum(y*y)]
            for i in range(3):
                r=np.abs(np.fft.irfft(Y*U[i],N)[:len(y)-m+1])/np.sqrt(e[m:]-e[:-m]+e[-1]/len(y)*.02*m); k=int(r.argmax()); B[i]=max(B[i],(round(float(r[k]),2),round((s+k)/R,2)))
        print(f.rsplit("/",1)[-1][:26],"ch",c,B,flush=True)
