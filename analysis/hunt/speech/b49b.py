import sys,glob; sys.path.insert(0,sys.argv[1]); from lib import *
sr=4000; x=np.fromfile(glob.glob(R+"/pcm/*49999-D9*")[0],np.int16).reshape(-1,2).astype(float); T=templates(sr); N=1<<17
import itertools
for ch,ts in((0,(101.91,630.65,997.24)),(1,(103.77,632.51,999.10))):
    acc=0
    for t0 in ts:
        a=x[int((t0-12)*sr):int((t0+15)*sr),ch]; C=Chunk(a,N,sr,(90,1700),1,len(a)); M=np.array([C.ncc(np.fft.rfft(t,N),len(t)) for t in T]); s=M[:,int(11.7*sr):int(12.4*sr)].max(1); k=np.argsort(-s)[:4]; print("LR"[ch],t0,[(AL[i],round(float(s[i]),2)) for i in k])
        y=np.fft.irfft(C.A,N)[int(11.5*sr):int(13.2*sr)]; acc=acc+y/np.linalg.norm(y)
    e=[acc[i:i+200].std() for i in range(0,len(acc),200)]; print("mean of three, envelope per 50ms",[int(1000*v) for v in e])
    C=Chunk(acc,1<<15,sr,(90,1700),0,int(1.2*sr)); s=[(float(q.max()),AL[i],round(q.argmax()/sr,2)) for i,t in enumerate(T) for q in [C.ncc(np.fft.rfft(t,1<<15),len(t))]]; print(sorted(s)[::-1][:5])
