"""Separate check of two results, without the code of analysis/mnat-sounds.
1. Season 21: long-term spectrum of each clip against that of every 0.4 s window of DELOCK.
2. RUN: level of the sound plus itself, 0.30 to 0.45 s later.
Use: python3 coordinator_check.py DELOCK RUN CLIP..."""
import subprocess,sys,numpy as np
SR=16000
def load(p,ss=0,t=None,sr=SR):
    a=["ffmpeg","-v","error","-nostdin","-ss",str(ss)]+(["-t",str(t)] if t else [])+["-i",p,"-vn","-ar",str(sr),"-ac","1","-f","f32le","-"]
    return np.frombuffer(subprocess.run(a,stdout=subprocess.PIPE).stdout,"<f4").astype(float)
edges=200*2**(np.arange(0,41)/12)          # half tones, 200 to 2000 Hz
def spec(x):
    F=np.abs(np.fft.rfft(x*np.hanning(len(x)),1<<17))**2; f=np.fft.rfftfreq(1<<17,1/SR)
    v=np.log10([F[(f>=a)&(f<b)].sum()+1e-12 for a,b in zip(edges,edges[1:])]); return v-v.mean()
d=load(sys.argv[1]); n=int(.4*SR); t=np.arange(0,len(d)-n,int(.05*SR)); keep=[i for i in t if d[i:i+n].std()>1e-3]
D=np.array([spec(d[i:i+n]) for i in keep]); tt=np.array(keep)/SR+.2
print("DELOCK windows",len(tt))
for p in sys.argv[3:]:
    x=load(p); x=x[int(.3*SR):-int(.3*SR)]; s=spec(x); c=D@s/np.linalg.norm(D,axis=1)/np.linalg.norm(s)
    k=c.argmax(); far=np.abs(tt-tt[k])>1; print(p.split("/")[-1][:8],"best %.3f at %.2f s; best more than 1 s away %.3f at %.2f s; 99th percentile %.3f"%(c[k],tt[k],c[far].max(),tt[far][c[far].argmax()],np.percentile(c,99)))
r=load(sys.argv[2],10,14,44100); L=range(int(.30*44100),int(.45*44100)); m=int(13.4*44100)
F=np.fft.rfft(r,1<<21); 
def lev(k): a=r[:m]+r[k:k+m]; return 10*np.log10((a**2).mean()/((r[:m]**2).mean()/2+(r[k:k+m]**2).mean()/2))
v=np.array([lev(k) for k in L]); k=v.argmin(); print("RUN 0:10-0:24: lowest level %.2f dB at %.2f ms; middle value of all delays %.2f dB; lowest elsewhere (over 3 ms away) %.2f dB"%(v[k],1000*L[k]/44100,np.median(v),v[np.abs(np.arange(len(v))-k)>132].min()))
