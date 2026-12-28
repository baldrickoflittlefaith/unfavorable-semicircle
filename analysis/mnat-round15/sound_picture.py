"""Does a soundtrack follow the picture of another video?   PY -B analysis/mnat-round15/sound_picture.py WORK > analysis/mnat-round15/sound_picture.txt    (torch with a graphics card; WORK keeps the measures of the sounds; marks in CHECKS.txt, 6)"""
import sys,json,os,subprocess,glob,numpy as np,torch; from scipy import ndimage as nd
W=sys.argv[1]; D="cuda"; torch.set_num_threads(1); FPS=5; M=json.load(open("viewer/web/manifest.json"))["videos"]; rng=np.random.default_rng(0)
where={os.path.basename(p):p for d in("archive-org/unfavorablesemicircle_201912/youtube2","one-offs","stabilitory-newing-BELT","stabilitory-newing-BROTHER","*") for p in glob.glob(d+"/**/*.*",recursive=True) if p.endswith((".webm",".mp4",".mkv")) and not p.startswith(("viewer","analysis"))}
def sound(p):
    r=subprocess.Popen(["nice","ffmpeg","-nostdin","-v","error","-threads","1","-t","1200","-i",p,"-map","0:a:0","-ar","8000","-f","f32le","-"],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE); ch=int(subprocess.run(["ffprobe","-v","error","-select_streams","a:0","-show_entries","stream=channels","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().strip(",") or 1); out=[]; n=8000//FPS
    while True:
        b=r.stdout.read(n*ch*4*3000)
        if len(b)<n*ch*4: break
        a=np.frombuffer(b[:len(b)//(n*ch*4)*(n*ch*4)],np.float32).reshape(-1,n,ch).mean(2); a=a-a.mean(1,keepdims=True); s=np.abs(np.fft.rfft(a[:,:1024]*np.hanning(1024)))**2; f=np.arange(513)*8000/1024; out.append(np.stack([10*np.log10((a**2).mean(1)+1e-7),np.log2((s@f)/(s.sum(1)+1e-9)+50)],1))
    r.wait(); return np.concatenate(out) if out else None
def picture(v):
    if not v.get("rate"): return None
    p="viewer/composites/"+v["pixels"]["src"].split("?")[0][3:]; 
    if not os.path.exists(p): return None
    a=np.fromfile(p,np.uint8).reshape(-1,3).astype(np.float32); f=v["rate"].get("webm") or list(v["rate"].values())[0]; n=int(len(a)/f*FPS)
    if n<60*FPS: return None
    i=np.minimum((np.arange(len(a))*FPS/f).astype(int),n-1); c=np.maximum(np.bincount(i,minlength=n),1); d=np.r_[0,np.abs(np.diff(a,axis=0)).mean(1)]; g=lambda x:np.bincount(i,x,n)/c; return np.stack([g(a.mean(1)),g(a[:,0]-a[:,2]),g(d)],1)
def norm(x):
    "slow changes removed, divided by the spread within 20 seconds (with a floor), so that no single jump counts much"
    f=np.array([.3,.03] if x.shape[1]==2 else [2.,2.,2.]); x=x-nd.uniform_filter1d(x,10*FPS,axis=0,mode="nearest"); s=np.sqrt(np.maximum(nd.uniform_filter1d(x*x,20*FPS,axis=0,mode="nearest"),0)); x=np.clip(x/np.sqrt(s*s+f*f),-3,3); return x-x.mean(0)
S,P={},{}
for v in M:
    n=v["title"]; q=picture(v)
    if q is not None: P.setdefault(v["pixels"]["src"].split("?")[1] if 0 else n,norm(q))
    f=where.get(v["file"])
    if f is None or v["duration"]<60 or v["audio"] in[s[1] for s in S.values()]: continue
    c=f"{W}/{v['audio']}.npy"; 
    if not os.path.exists(c): x=sound(f); np.save(c,x if x is not None else np.zeros((0,2)))
    x=np.load(c)
    if len(x)>=60*FPS and x[:,0].std()>.2: S[n]=(norm(x),v["audio"])
print(f"{len(S)} different sounds, {len(P)} pictures of a minute or more, {sum(len(s[0]) for s in S.values())/FPS/3600:.1f} hours of sound",flush=True)
def table(x,pics,least=60*FPS):
    "best z of one sound against each picture: list of (z, shift, measure, direction, r)"
    out=[]; X=torch.tensor(x.T.copy(),device=D,dtype=torch.float32)
    for y in pics:
        n=len(x)+len(y); n=2**int(np.ceil(np.log2(n))); Y=torch.tensor(np.stack([y,y[::-1]]).transpose(0,2,1).copy(),device=D,dtype=torch.float32); fx=torch.fft.rfft(X,n); fx1=torch.fft.rfft(X**2,n); o=torch.fft.rfft(torch.ones(len(x),device=D),n)
        fy=torch.fft.rfft(Y,n); fy1=torch.fft.rfft(Y**2,n); p=torch.fft.rfft(torch.ones(len(y),device=D),n); I=lambda a:torch.fft.irfft(a,n); c=I(fx[None,:,None]*fy[:,None].conj()); a=I(fx1[:,None]*p.conj()); b=I(o*fy1.conj()); m=I(o*p.conj()).round()
        r=c/torch.sqrt((a[None]*b[:,None]).clamp_min(1)); z=torch.where(m>=least,r*m.sqrt(),torch.zeros_like(r)).abs(); j=int(z.argmax()); d,q,w,s=np.unravel_index(j,z.shape); s=s if s<len(x) else s-n; out.append((float(z.flatten()[j]),s/FPS,("loudness","pitch")[q]+" with "+("brightness","red less blue","change")[w],"forwards" if d==0 else "backwards",float(r[d,q,w,s%n])))
    return out
def mix(y): k=5*FPS; n=len(y)//k; return np.concatenate([y[i*k:i*k+k] for i in rng.permutation(n)]+[y[n*k:]])
N=list(P); R=[]; null=[]; own=[]
for n,(x,_) in S.items():
    t=table(x,[P[k] for k in N]); u=table(x,[mix(P[k]) for k in N])
    for k,a in zip(N,t): (own if k==n else R).append((a,n,k))
    null+=[a[0] for a in u]
null=np.array(null); lim=null.max(); print(f"null, {len(null)} pairs with the pictures in blocks of 5 seconds in random order: 99.9% {np.quantile(null,.999):.2f}, highest {lim:.2f}")
R.sort(key=lambda q:-q[0][0]); show=lambda q:f"   z {q[0][0]:.2f} r {q[0][4]:.2f} shift {q[0][1]:.1f} s {q[0][2]}, {q[0][3]}: sound of {q[1]}, picture of {q[2]}"
print(f"OTHER VIDEOS: above the highest of the null {sum(q[0][0]>lim for q in R)} of {len(R)}"); print("\n".join(show(q) for q in R[:40]))
own.sort(key=lambda q:-q[0][0]); print(f"OWN PICTURE: above the highest of the null {sum(q[0][0]>lim for q in own)} of {len(own)}"); print("\n".join(show(q) for q in own[:30]),flush=True)
ns=list(S); ok=0; sh=[]
for i in range(40):
    n=ns[rng.integers(len(ns))]; k=N[rng.integers(len(N))]; x=S[n][0].copy(); y=P[k][:,0]; m=min(len(x),len(y)); s=rng.integers(0,len(x)-m+1); raw=np.load(f"{W}/{S[n][1]}.npy").copy()
    if y.std()<.1: ok+=0; sh.append((n,k,"flat picture")); continue
    raw[s:s+m,0]+=3*y[:m]; t=table(norm(raw),[P[k]])[0]; good=t[0]>lim and abs(t[1]-s/FPS)<.5; ok+=good; sh.append((n,k,round(t[0],1))) if not good else 0
print(f"planted, +-3 decibels: found {ok} of 40; missed: {sh}")
