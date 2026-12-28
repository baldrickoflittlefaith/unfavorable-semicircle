"""Pictures made here, mixed in known ways and saved like BRING; does the method name the mix?   -> controls.txt"""
import sys,subprocess,os; sys.path[:0]=["analysis/bring-unmixed","analysis/turned"]
from method import *; from scipy.ndimage import gaussian_filter as G
T=sys.argv[1]; n=147; rng=np.random.default_rng(7); size=os.path.getsize([f for f in __import__("glob").glob("one-offs/second-channel/*BRING*.webm")][0])
rate=max(4,int(size*8/360.2/1000)-0) ; import json
rate=int(json.loads(subprocess.run(["ffprobe","-v","error","-show_entries","packet=size","-select_streams","v","-of","json",__import__("glob").glob("one-offs/second-channel/*BRING*.webm")[0]],capture_output=True,text=True,stdin=subprocess.DEVNULL).stdout and str(sum(int(p["size"]) for p in json.loads(subprocess.run(["ffprobe","-v","error","-show_entries","packet=size","-select_streams","v","-of","json",__import__("glob").glob("one-offs/second-channel/*BRING*.webm")[0]],capture_output=True,text=True,stdin=subprocess.DEVNULL).stdout)["packets"])))*8/360.2/1000)
print("picture stream of BRING, kbit/s:",rate)
import pictures; A=pictures.pictures(); names=[k for k in A if any(k.upper().startswith(x) for x in ("RAPID","CLEAN","BROAD","LOCK","BRILL")) and min(A[k].shape[:2])>=147]; print("pieces from",names)
def source(i):
    if i%2:
        k=names[(i//2)%len(names)]; a=A[k]
        for _ in range(200):
            y,x=rng.integers(0,a.shape[0]-146),rng.integers(0,a.shape[1]-146); q=a[y:y+n,x:x+n]
            if np.isfinite(q).all(2).mean()>.4: break
        ok=np.isfinite(q); q=np.where(ok,q,rng.choice(q[ok],q.shape)); return q.astype(float)+rng.normal(0,8,q.shape)
    z=rng.normal(size=(n,n,3))*.6+rng.normal(size=(n,n,1)); s=[0,.7,1.5][i//2%3]; z=G(z,(s,s*2,0)) if s else z; z/=z.std(); y,x,h=rng.integers(0,90),rng.integers(0,90),rng.integers(30,57); z[y:y+h,x:x+h]+=1.2; return z
def contrast(z): lo,hi=np.quantile(z,[.57,.63]); return np.clip((z-lo)/(hi-lo),0,1)*255
def mixed(P,C,m,a,s):
    f={"average":(1-a)*P+a*C,"lighter":(1-a)*P+a*np.maximum(P,C),"darker":(1-a)*P+a*np.minimum(P,C),"difference":(1-a)*P+a*abs(P-C),"subtract":P-a*C,"whole pixels":C}[m]
    k=rng.random((n,n,1))<s; return np.clip(np.where(k,f,P),0,255)
def saved(M):
    v=np.zeros((10806,3)); k=np.arange(10806)*2-3; ok=(k>=0)&(k<n*n); v[ok]=M.reshape(-1,3)[k[ok]]; b=np.repeat(np.round(v).astype(np.uint8),2500,0).tobytes(); f=T+"/c.webm"
    subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","50x50","-r","30","-i","-","-c:v","libvpx","-b:v",f"{rate}k","-pix_fmt","yuv420p","-threads","1",f],input=b)
    r=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-pix_fmt","rgb24","-fps_mode","passthrough","-f","rawvideo","-"],stdin=subprocess.DEVNULL,capture_output=True).stdout; return np.frombuffer(r,np.uint8).reshape(-1,50,50,3)[:,8:42,8:42].mean((1,2))
for m in ("average","lighter","darker","difference","subtract","before","whole pixels"):
    got=[]
    for i in range(20):
        z=source(i); t=int(rng.choice([1,3])); a=rng.uniform(.12,.35); s=rng.uniform(.3,1)
        if m=="before": z=(z-z.mean())/z.std(); M=contrast((1-a)*z+a*np.rot90(z,t))
        else: P=contrast(z); M=mixed(P,np.rot90(P,t),m,a,s*(.5 if m=="whole pixels" else 1))
        O,_=orbits(lay(saved(M))); c=call(all4(O)); right=c==("no steps" if m in("before","whole pixels") else f"{m} {t}"); got.append((right,c,t,round(a,2),round(s,2)))
    print(m,sum(g[0] for g in got),"of 20; wrong:",[g[1:]+(i,) for i,g in enumerate(got) if not g[0]],flush=True)
