#!/usr/bin/env python3
"""Every copy of either half of the handshake. python3 -I hs_all.py DDR_DONE.mp4 THRESHOLD FILES.tsv [more audio files ...]
First half 0.22-0.72 s and second half 0.72-1.20 s of DDR DONE's clean copy, correlated at 4 kHz (100-1900 Hz, normalised) at normal speed with every file. Prints peaks over the threshold and each file's best."""
import sys,subprocess,numpy as np
R=4000; N=1<<18
def bp(x): F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); F[(f<100)|(f>1900)]=0; return np.fft.irfft(F,len(x))
def rd(f): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:a:0","-ar",str(R),"-ac","2","-f","s16le","-"],capture_output=True).stdout,np.int16).reshape(-1,2)
z=bp(rd(sys.argv[1])[:8000,0].astype(float)); T=[z[int(a*R):int(b*R)] for a,b in((.22,.72),(.72,1.19))]; U=[np.conj(np.fft.rfft(t/np.sqrt(t@t),N)) for t in T]; th=float(sys.argv[2])
S=[(l.split("\t")[0],int(l.split("\t")[1])) for l in open(sys.argv[3])]+[(f,0) for f in sys.argv[4:]]
for p,c in S:
    X=np.memmap(p,np.int16,"r").reshape(-1,c) if c else rd(p)
    for ch in range(X.shape[1]):
        if ch and X.shape[1]==2 and np.array_equal(X[:200000,0],X[:200000,1]): continue
        H=[];B=[0,0]
        for s in range(0,len(X),N-2100):
            y=np.asarray(X[s:s+N,ch],float)
            if len(y)<2100 or y.std()<1: continue
            y=bp(y); Y=np.fft.rfft(y,N); cs=np.concatenate([[0],np.cumsum(y*y)]); fl=cs[-1]/len(y)*.02
            for h in(0,1):
                m=len(T[h]); q=np.abs(np.fft.irfft(Y*U[h],N)[:len(y)-m+1])/np.sqrt(cs[m:]-cs[:-m]+fl*m); B[h]=max(B[h],float(q.max()))
                while True:
                    k=int(q.argmax())
                    if q[k]<th: break
                    H.append((round((s+k)/R,2),"first" if h==0 else "second",round(float(q[k]),2))); q[max(0,k-1500):k+1500]=0
        print(p.rsplit("/",1)[1][:26],"ch",ch,"best first %.2f second %.2f"%tuple(B),len(H),"copies",sorted(set(H))[:40],flush=True)
