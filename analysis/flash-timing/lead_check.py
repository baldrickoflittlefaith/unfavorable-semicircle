# separate check: does LIMIT's left channel at 12:50-21:10 come back 2,317.2 s later?   usage: python lead_check.py LIMIT.webm OUT.mp3
import sys,subprocess,numpy as np
from scipy.signal import stft
def get(a,d,sr=12000): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ss",str(a),"-t",str(d),"-af","pan=mono|c0=c0","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout,"f4")
A=get(760,520); B=get(760+2300,524); sr=12000
def spec(x): f,t,Z=stft(x,sr,nperseg=1024,noverlap=1024-600); P=np.log10(np.abs(Z[2:350])+1e-5); return P       # 50 ms steps
a,b=spec(A),spec(B); print("lengths",len(A)/sr,len(B)/sr)
S=[(774.8,790.2),(884.2,899.4),(904.2,922.4),(1051.1,1066.5),(1073.5,1090.6),(1251.4,1266.0)]   # sound 6 cut 1 s short: its repeat runs to the end of the file
for i,(s,e) in enumerate(S,1):
    p=a[:,int((s-760)/.05):int((e-760)/.05)]; k=p.shape[1]; p0=p-p.mean(1,keepdims=True); r=[]
    for j in range(b.shape[1]-k): q=b[:,j:j+k]; q=q-q.mean(1,keepdims=True); r.append((p0*q).sum()/np.sqrt((p0**2).sum()*(q**2).sum()+1e-9))
    r=np.array(r); m=int(r.argmax()); far=np.abs(np.arange(len(r))-m)>40; print("sound",i,"best match %.2f, %.2f s later | best anywhere else %.2f"%(r[m],m*.05+3060-round((s-760)/.05)*.05-760,r[far].max()))
def cut(s,d): x=get(s,d,44100); return x/np.abs(x).max()*.6
g=np.zeros(22050,"f4"); z=np.concatenate([cut(774.8,15.4),g,cut(774.8+2317.2,15.4),g,cut(904.2,18.2),g,cut(904.2+2317.2,18.2)])
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","44100","-ac","1","-i","-","-b:a","96k",sys.argv[2]],input=z.tobytes(),check=True)
