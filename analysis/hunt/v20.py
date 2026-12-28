import csv,sys,subprocess,numpy as np,collections as C
R=[r for r in csv.DictReader(open("WORK_FOLDER/hunt/videos.csv",encoding="utf-8")) if r["series"]=="unnamed"]; sr=8000
dec=lambda p:np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-map","0:a:0","-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
import glob; D=dec(glob.glob("one-offs/*/*DELOCK-N*")[0]); print("DELOCK s",len(D)/sr); N=1<<(len(D)+sr*8).bit_length(); FD=np.fft.rfft(D,N); cs=np.concatenate([[0],np.cumsum(D*D)])
v=[r for r in R if r["season"]=="20"]; path={r["audio_md5"]:r["path"] for r in v}; cnt=C.Counter(r["audio_md5"] for r in v); pos={}
for h,p in path.items():
    a=dec(p); q=np.fft.irfft(FD*np.conj(np.fft.rfft(a,N)),N)[:len(D)-len(a)+1] if len(a)<len(D) else np.zeros(1); e=np.sqrt(np.maximum(cs[len(a):len(a)+len(q)]-cs[:len(q)],1e-9))*np.linalg.norm(a); r=np.abs(q)/e; i=int(r.argmax()); pos[h]=(i/sr,r[i],len(a)/sr)
for h,(t,c,l) in sorted(pos.items(),key=lambda x:x[1][0]): print(h[:8],"n",cnt[h],"at %.2f s"%t,"corr %.2f"%c,"len %.2f"%l,{r["char"] for r in v if r["audio_md5"]==h})
