# usage: python same_word.py > same_word.txt   (project folder; numpy, ffmpeg, matplotlib)
import json,subprocess,numpy as np
SR=16000
F="archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/♐574016.mp4"
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",F,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,"f4")
t=np.load("analysis/voice-hunt/inputs/voice-reading-16k.npy"); S=json.load(open("viewer/review/segments.json"))
def spec(a):
    n,h=400,160; f=np.abs(np.fft.rfft(np.stack([a[i:i+n]*np.hanning(n) for i in range(0,len(a)-n,h)]),1024))**2
    e=np.geomspace(900,2400,17)*1024/SR           # above the steady hum of 574016
    return np.log(np.stack([f[:,int(e[i]):int(e[i+1])+1].mean(1) for i in range(16)],1)+1e-9)
def z(E): E=np.maximum(E,E.max()-9); return (E-E.mean(0))/(E.std()+1e-6)
def dtw(a,b):
    d=((a[:,None]-b[None])**2).mean(2); D=np.full((len(a)+1,len(b)+1),1e9); D[0,0]=0
    for i in range(len(a)):
        for j in range(len(b)): D[i+1,j+1]=d[i,j]+min(D[i,j],D[i,j+1],D[i+1,j])
    return D[-1,-1]/(len(a)+len(b))
E=spec(x); b=np.convolve(E[:,:].mean(1),np.ones(5)/5,"same"); live=b[:2090]; th=np.percentile(live,50)+1.2; seg=[];s=None
for i,v in enumerate(live>th):
    if v and s is None: s=i
    if (not v or i==len(live)-1) and s is not None:
        if seg and s-seg[-1][1]<25: seg[-1][1]=i
        elif i-s>12: seg.append([s,i])
        s=None
print("sounds cut, start-end s:",[(round(p/100,2),round(q/100,2)) for p,q in seg])
W=[z(spec(x[p*160:q*160+400])) for p,q in seg]
C=[z(spec(t[int((q["start"]-.02)*SR):int((q["start"]+q["length"]+.05)*SR)])) for q in S]
def pairs(L): return np.array([dtw(L[i],L[j]) for i in range(len(L)) for j in range(i)])
w,c=pairs(W),pairs(C); print("574016:",len(W),"sounds, pair distance median %.3f, range %.3f-%.3f"%(np.median(w),w.min(),w.max()))
print("36 different characters: median %.3f, closest tenth below %.3f"%(np.median(c),np.quantile(c,.1)))
print("typical 574016 pair is closer than %.1f%% of different-character pairs (mark: 90)"%(100*(c>np.median(w)).mean()))
print("starts, gaps s:",np.diff([p for p,q in seg])/100)
