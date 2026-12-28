import json,subprocess,glob,numpy as np
from concurrent.futures import ThreadPoolExecutor
P="PROJECT_FOLDER"; m=json.load(open(P+"/viewer/web/manifest.json"))["videos"]
SR=48000
def one(v):
    f=[p for p in glob.glob(P+"/*/**/"+glob.escape(v["file"]),recursive=True) if "/viewer/" not in p][0]
    d=v["duration"]; seg=min(d,120)
    a=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(max(0,d*.3 if d>400 else 0)),"-t",str(seg),"-i",f,"-map","0:a","-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)
    L,R=a.T.astype(float); rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
    c=np.corrcoef(L,R)[0,1] if L.std()>1e-6 and R.std()>1e-6 else float("nan")
    x=L if rms(L)>=rms(R) else R; n=8192; k=len(x)//n
    if k<2: return v,None
    X=np.abs(np.fft.rfft(x[:k*n].reshape(k,n)*np.hanning(n),axis=1))**2; p=X.mean(0); fr=np.fft.rfftfreq(n,1/SR); cs=p.cumsum()/p.sum()
    flat=np.exp(np.log(p+1e-12).mean())/p.mean(); e=X.sum(1); sil=(e<e.max()*1e-5).mean()
    return v,(rms(L),rms(R),c,x.mean(),fr[p.argmax()],fr[np.searchsorted(cs,.5)],fr[np.searchsorted(cs,.99)],fr[np.searchsorted(cs,.9999)],flat,sil)
with ThreadPoolExecutor(6) as ex: R=list(ex.map(one,m))
seen=set(); print("id | L dB | R dB | corr | dc | peakHz | medianHz | 99% | 99.99% | flat | silent")
for v,r in R:
    if v["audio"] in seen: continue
    seen.add(v["audio"])
    print(v["coll"],v["label"],"|"," | ".join("%.3g"%q for q in r) if r else "too short")
