"LOVE: the soundtrack taken apart into the two sounds of which it is the sum. Run from the project folder; writes two sounds to the folder named."
import numpy as np, subprocess, sys, resource, wave as W
from scipy.signal import butter,sosfiltfilt
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
w=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","one-offs/second-channel/LOVE-y7FTAXLzWzg.webm","-f","f32le","-ac","1","-ar","44100","-"],stdout=subprocess.PIPE).stdout,np.float32)
L=np.array([-.59,-.41,-.11,.07])
d=np.abs(w[:,None]-L);k=d.argmin(1);ok=d.min(1)<.05
flat=np.r_[False,(np.abs(np.diff(w))[1:]<.04)&(np.abs(np.diff(w))[:-1]<.04),False];ok&=flat
print("samples at one of the four heights: %.3f"%ok.mean())
i=np.where(ok,np.arange(len(w)),0);np.maximum.accumulate(i,out=i);k=k[i]           # elsewhere the last sure height is kept
A=(k>=2)*2.-1;B=(k%2)*2.-1
Q=11025;n=len(w)//Q
up,dn=[],[]
for q in range(n):
    s=slice(q*Q,q*Q+Q);o=ok[s];a=A[s][o]>0;b=B[s][o]>0
    if a.sum()>500 and (~a).sum()>500: up.append(b[a].mean());dn.append(b[~a].mean())
up,dn=np.array(up),np.array(dn);print("share of the fine step up, in quarter seconds, with the coarse sound up / down: %.3f %.3f, correlation of the two over %d quarters: %.2f"%(up.mean(),dn.mean(),len(up),np.corrcoef(up,dn)[0,1]))
j=np.flatnonzero(np.diff(A));jb=np.flatnonzero(np.diff(B));p=np.searchsorted(j,jb);near=np.minimum(np.abs(jb-j[np.clip(p,0,len(j)-1)]),np.abs(jb-j[np.clip(p-1,0,len(j)-1)]))
print("jumps of the coarse sound %d, of the fine one %d; fine jumps within 5 samples of a coarse one %.2f, by chance %.2f"%(len(j),len(jb),(near<=5).mean(),1-np.exp(-11*len(j)/len(w))))
e=np.array([(np.diff(B[q*882:q*882+882])!=0).sum() for q in range(len(w)//882)],float)      # 0.02 s steps
on=np.convolve(e,np.ones(3)/3,"same")>1;st=np.flatnonzero(np.diff(on.astype(int))==1)*.02;en=np.flatnonzero(np.diff(on.astype(int))==-1)*.02
print("bursts of the fine sound:",len(st),"first",np.round(st[:14],2))
x=(e>1)-np.mean(e>1.);ac=np.correlate(x,x,"full")[len(x)-1:];ac/=ac[0]
t=np.argsort(ac[15:150])[::-1][:6]+15;print("rhythm of the fine sound: best distances (s)",[(round(q*.02,2),round(float(ac[q]),2)) for q in t])
for n_,q in (("coarse",A),("fine",B)):
    f=np.abs(np.fft.rfft((q-q.mean())[:len(q)//2*2]))**2;h=np.fft.rfftfreq(len(q)//2*2,1/44100)
    b=[f[(h>=u)&(h<v)].sum()/f.sum() for u,v in ((0,100),(100,300),(300,1000),(1000,4000),(4000,22050))];print(n_,"power in 0-100-300-1,000-4,000-22,050 Hz:",np.round(b,2))
    y=sosfiltfilt(butter(4,[40,5000],"band",fs=44100,output="sos"),q)
    with W.open(sys.argv[1]+"/love-"+n_+".wav","wb") as o:o.setparams((1,2,44100,0,"NONE",""));o.writeframes((np.clip(y*.25,-1,1)*32767).astype("<i2").tobytes())
