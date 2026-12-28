import numpy as np,subprocess,glob,json,sys
from concurrent.futures import ThreadPoolExecutor
P="PROJECT_FOLDER"; S=sys.argv[1]
def load(f,ss=None,t=None):
    a=["ffmpeg","-nostdin","-v","error"]+(["-ss",str(ss)] if ss is not None else [])+(["-t",str(t)] if t else [])+["-i",f,"-map","0:a","-ac","2","-ar","48000","-f","s16le","-"]
    return np.frombuffer(subprocess.run(a,stdout=subprocess.PIPE).stdout,np.int16).reshape(-1,2).astype(np.float32)
def png(a,p):
    a=np.clip(a,0,255).astype(np.uint8); subprocess.run(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","gray","-s",f"{a.shape[1]}x{a.shape[0]}","-i","-",p],input=a.tobytes(),check=True)
def norm(x): a,b=np.percentile(x,[2,98]); return (x-a)/(b-a+1e-9)*255
def dec(x,k): n=len(x)//k; b=x[:n*k].reshape(n,k); return b.max(1)-np.sort(b,1)[:,k//20:k//4].mean(1), b.mean(1)
def period(y,lo=12,hi=2500):
    y=y-y.mean(); n=len(y); m=1<<(2*n-1).bit_length(); ac=np.fft.irfft(abs(np.fft.rfft(y,m))**2,m)[:hi+30]; ac=ac/np.arange(n,n-hi-30,-1)/(ac[0]/n+1e-9)
    med=np.array([np.median(ac[max(1,i-25):i+26]) for i in range(lo,hi)]); r=ac[lo:hi]-med; i=int(r.argmax()); return lo+i,round(float(r[i]),2)
lock=load(glob.glob(P+"/one-offs/first-channel/*LOCK-P5*")[0])
print("LOCK",len(lock)/48000)
for ch,nm in ((0,"L"),(1,"R")):
    pk,mn=dec(lock[:,ch],128 if ch==0 else 100); src=pk if ch==0 else mn; rate=48000/(128 if ch==0 else 100)
    tiles=[]
    for t in range(0,1640,20):
        seg=src[int(t*rate):int((t+20)*rate)]; w,r=period(seg); tiles.append((t,w,r))
    print(nm,"strong 20s windows:",[x for x in tiles if x[2]>.25][:45])
    np.save(f"{S}/lock_{nm}.npy",src)
ex=json.load(open(P+"/viewer/web/manifest.json"))["videos"]; seen=set(); jobs=[]
for v in ex:
    if v["audio"] in seen: continue
    seen.add(v["audio"]); jobs.append(v)
def scr(v):
    f=[p for p in glob.glob(P+"/*/**/"+glob.escape(v["file"]),recursive=True) if "/viewer/" not in p][0]; best=[]
    d=v["duration"]
    for ss in [0] if d<60 else [d*q for q in (.02,.2,.4,.6,.8)]:
        a=load(f,ss,20)
        if len(a)<48000*3: continue
        for ch in (0,1):
            if a[:,ch].std()<3: continue
            w,r=period(dec(a[:,ch],100)[1]); best.append((r,w,"LR"[ch],round(ss)))
    return v["coll"]+" "+v["label"],sorted(best,reverse=True)[:2]
with ThreadPoolExecutor(6) as e:
    for n,b in e.map(scr,jobs):
        if b and b[0][0]>.2: print(n,b)
