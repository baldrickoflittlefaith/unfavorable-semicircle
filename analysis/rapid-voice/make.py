"""Damages the known pieces as RAPID is.  PY -B analysis/rapid-voice/make.py WORK fit|all > ...
fit: the noise's strength, from every third training speech piece. all: every piece, WORK/d/NAME.npy, and the agreement with RAPID."""
import sys,os,json,numpy as np; sys.path.insert(0,"analysis/rapid-voice"); import damage as D
W,mode=sys.argv[1:3]; SR=44100; r=np.fromfile(W+"/rapid-webm.f32","<f4").astype(float)[SR:49*SR]; T=D.stats(r); L=48*SR; os.makedirs(W+"/d",exist_ok=True)
f=np.fft.rfftfreq(8192*4,1/SR); w=np.hanning(8192*4); P=np.sqrt(np.mean([np.abs(np.fft.rfft(r[i:i+len(w)]*w))**2 for i in range(0,L-len(w),16384)],0)); k=f<=82; SH=(f[k],P[k]*(f[k]>=15))
FC=np.sqrt(D.EDGE[1:]*D.EDGE[:-1])
GAIN=8
def damage(s,seed,h=None,rounds=5):
    """-> damaged wave, settings. h: strength of the noise against the rumble (1 = as strong); None = fitted"""
    rng=np.random.default_rng(seed); n=len(s); ru=D.rumble(n,rng,SH); no=rng.normal(size=n); fit=h is None; h=h or .05; Q=np.fft.rfft(s/s.std()); F=np.fft.rfftfreq(n,1/SR); eq=np.zeros(12); g=.15; loss=.8     # loss: jumps left after the two coders
    for q in range(rounds):
        H=10**(np.interp(np.log(np.maximum(F,1)),np.log(FC),eq)/20)*(F>45)/np.sqrt(1+(F/9000)**8); z=np.fft.irfft(Q*H,n); z/=z.std()
        for _ in range(4):       # strength of the sound, to RAPID's number of jumps
            y=np.clip(GAIN*(ru+g*z+h*no),-1,1); c=loss*len(D.jumps(y))/n*SR; g=float(np.clip(g*(T["rate"]/c)**.7,.002,1.5))
        if q==rounds-1: break
        y=.945*np.clip(GAIN*(ru+g*z+h*no),-1,1); b=len(D.jumps(y))/n*SR; t=D.stats(D.coder(D.mp3(y))); loss=t['rate']/max(b,1); e=np.clip(T['band']-t['band'],-8,8); eq=np.clip(eq+.7*(e-np.average(e)),-20,20)
        if fit: h=float(np.clip(h*(T["q"][0]/max(t["q"][0],40))**.6,0.002,.3))
    y=.945*np.clip(GAIN*(ru+g*z+h*no),-1,1); return D.coder(D.mp3(y)),dict(g=g,h=h,eq=np.round(eq,1).tolist())
def check(y):
    t=D.stats(y); return dict(high=abs(t["high"]-T["high"])<=.05,rate=abs(t["rate"]/T["rate"]-1)<=.2,q=bool(np.all(np.abs(t["q"]/T["q"]-1)<=.3)),band=int((np.abs(t["band"]-T["band"])<=4).sum())>=10),t
if __name__=="__main__":
    rows=[l.split("\t") for l in open(W+"/list.tsv").read().splitlines()]; print("RAPID:",D.text(T))
    if mode=="fit":
        A=[r for r in rows if r[1] in ("reading","list") and r[2]=="train"][::3]; hs=[]
        for i,a in enumerate(A): y,o=damage(np.load(f"{W}/k/{a[0]}.npy").astype(float),i); c,t=check(y); hs.append(o["h"]); print(a[0],a[3],f"g {o['g']:.3f} h {o['h']:.3f}",c,D.text(t),flush=True)
        print("strength of the noise, middle:",np.median(hs)); json.dump(float(np.median(hs)),open(W+"/h.json","w"))
    else:
        h=json.load(open(W+"/h.json"))
        for i,a in enumerate(rows): y,o=damage(np.load(f"{W}/k/{a[0]}.npy").astype(float),1000+i,h); c,t=check(y); np.save(f"{W}/d/{a[0]}.npy",y.astype("f4")); print(*a,f"g {o['g']:.3f}",*[f"{k}:{'yes' if v else 'NO'}" for k,v in c.items()],D.text(t),sep="\t",flush=True)
