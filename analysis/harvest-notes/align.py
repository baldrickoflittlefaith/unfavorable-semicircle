"""1c: line the seven copies up to a fraction of a sample and save them. python align.py HARVEST.webm OUT.npz > align.txt
Lag of each copy against copy 2 in 2 s windows (44.1 kHz, 200-3500 Hz, 625 Hz multiples cut), by the peak of the correlation with a curve through its top; then a straight line through the lags."""
import sys,subprocess,numpy as np
from scipy.signal import resample_poly
R=44100; T=[614.207,3392.607,3662.729,7925.596,10511.051,15257.485,17842.941]; D=40; PAD=.05
def rd(t,d): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-ss","%.6f"%t,"-t","%.6f"%d,"-i",sys.argv[1],"-map","0:a:0","-ac","1","-ar",str(R),"-f","f32le","-"],capture_output=True,check=True).stdout,"<f4").astype(float)
def bp(x,a,b,cut=True):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); k=(f<a)|(f>b)
    if cut:
        for m in range(625,int(b)+9,625): k|=abs(f-m)<6
    F[k]=0; return np.fft.irfft(F,len(x))
n=D*R; P=int(PAD*R); raw=[]
for t in T: x=rd(t-PAD,D+2*PAD+.1); raw.append(x[:n+2*P])
B=[bp(x,200,3500) for x in raw]; ref=B[1]; W=2*R; m=600; out=[]
def lag(b,i):
    p=ref[i:i+W]; z=b[i-m:i+W+m]; r=np.correlate(z,p,"valid") if False else np.fft.irfft(np.fft.rfft(z,1<<18)*np.conj(np.fft.rfft(p,1<<18)),1<<18)[:2*m+1]
    k=int(r.argmax()); k=min(max(k,1),2*m-1); d=.5*(r[k-1]-r[k+1])/(r[k-1]-2*r[k]+r[k+1]); c=r[k]/np.sqrt((p@p)*(z[k:k+W]@z[k:k+W])); return k+d-m,c
for j,b in enumerate(B):
    t=np.arange(4,30.5,1.0); v=np.array([lag(b,P+int(s*R)) for s in t]); g=abs(v[:,0]-np.median(v[:,0]))<3; c=np.polyfit(t[g],v[g,0],1); res=v[g,0]-np.polyval(c,t[g])
    print("copy %d at %.6f s: lag %.3f samples, slope %.4f samples in 28 s, scatter %.3f samples, windows in line %d of %d, match %.2f"%(j+1,T[j]+v[g,0].mean()/R,v[g,0].mean(),c[0]*28,res.std(),g.sum(),len(t),np.median(v[:,1])))
    L=v[g,0].mean(); F=np.fft.rfft(raw[j]); f=np.fft.rfftfreq(len(raw[j]),1/R); y=np.fft.irfft(F*np.exp(2j*np.pi*f*L/R),len(raw[j]))[P:P+n]; out.append(y)
S=np.array(out); a,b=4*R,int(32.2*R); C=np.array([bp(x,60,3500)[a:b] for x in S]); q=C[[1,3,4]].mean(0)
gain=np.array([(c@q)/(q@q) for c in C]); priv=np.array([(c-g*q).std() for c,g in zip(C,gain)]); print("loudness of the shared part in each copy",gain.round(3)); print("rms of what is private to each copy",priv.round(4),"; shared part %.4f"%q.std())
np.savez(sys.argv[2],S=S.astype(np.float32),gain=gain,priv=priv,R=R)
