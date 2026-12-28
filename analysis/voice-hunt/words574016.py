"""words574016.py FILE TEMPLATE.npy SEGMENTS.json OUTDIR: cuts the spoken words of 574016, compares them with each other and with the 36 known clips by (a) waveform and (b) time-warped spectral shape (DTW on 20 mel-like bands), which survives small changes of speed and pitch glide"""
import sys,json,subprocess,os,numpy as np,soundfile as sf
AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; SR=16000
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
def spec(a): 
    n=400; h=160; w=np.hanning(n); F=np.abs(np.fft.rfft(np.stack([a[i:i+n]*w for i in range(0,len(a)-n,h)]),1024))**2; e=np.geomspace(150,1500,21)*1024/SR; return np.log(np.stack([F[:,int(e[i]):int(e[i+1])+1].mean(1) for i in range(20)],1)+1e-9)
E=spec(x); band=E[:,8:].mean(1); th=np.percentile(band,55)+1.3; on=np.convolve(band>th,np.ones(7)/7,"same")>.5; seg=[];s=None
for i,v in enumerate(on):
    if v and s is None: s=i
    if not v and s is not None:
        if seg and s-seg[-1][1]<25: seg[-1][1]=i
        elif i-s>12: seg.append([s,i])
        s=None
print("segments",[(round(a/100,2),round(b/100,2)) for a,b in seg])
W=[x[int(a*160):int(b*160)+400] for a,b in seg]; t=np.load(sys.argv[2]); T=[t[int((q["start"]-.02)*SR):int((q["start"]+q["length"]+.05)*SR)] for q in json.load(open(sys.argv[3]))]
def nx(a,b):
    n=1<<int(np.ceil(np.log2(len(a)+len(b)))); return np.abs(np.fft.irfft(np.fft.rfft(a,n)*np.conj(np.fft.rfft(b,n)),n)).max()/np.sqrt((a**2).sum()*(b**2).sum())
def z(E): E=E-E.max()+0; E=np.maximum(E,E.max()-9); return (E-E.mean(0))/ (E.std()+1e-6)
def dtw(a,b):
    d=((a[:,None]-b[None])**2).mean(2); D=np.full((len(a)+1,len(b)+1),1e9); D[0,0]=0
    for i in range(len(a)):
        for j in range(len(b)): D[i+1,j+1]=d[i,j]+min(D[i,j],D[i,j+1],D[i+1,j])
    return D[-1,-1]/(len(a)+len(b))
print("waveform match between words"); M=np.array([[nx(a,b) for b in W] for a in W]); print(M.round(2))
for i,a in enumerate(W):
    c=[nx(a,b) for b in T]; k=int(np.argmax(c)); q=np.array([dtw(z(spec(a)),z(spec(b))) for b in T]); o=q.argsort()[:4]; print(i,round(seg[i][0]/100,2),"waveform best",AL[k],round(c[k],2),"| shape best"," ".join(f"{AL[j]}:{q[j]:.2f}" for j in o)); sf.write(f"{sys.argv[4]}/574016_word{i:02d}.wav",np.pad(a/abs(a).max()*.7,8000),SR)
