"""Every picture at its true size, one colour per original pixel, NaN where no frame shows it. Writes OUT.npz.   python3 -I analysis/speckle/build.py OUT.npz   (project folder)"""
import numpy as np, sys
from PIL import Image
C="viewer/composites/"; O=C+"one-offs/"; S=C+"series/"; D="sources/community-wiki/docs/"; W="analysis/widths-and-delock/data/"
r=lambda *n: np.concatenate([np.fromfile(i,np.uint8).reshape(-1,3) for i in n]).astype(np.float32)
png=lambda n: np.asarray(Image.open(n).convert("RGB")).astype(np.float32)
def place(a,f,ph,n):
    "videos faster than 30 a second: frame t shows pixel floor(t*f/30+ph)"
    g=np.full((n,3),np.nan,np.float32); p=np.floor(np.arange(len(a))*f/30+ph).astype(int); ok=(p<n)&(p>=0); g[p[ok]]=a[ok]; return g
def first(a,f,n):
    "videos slower than 30: average the frames of each pixel, at the phase where the fewest repeats change"
    d=np.abs(np.diff(a,axis=0)).max(1)>6; best=None
    for ph in np.arange(0,1,1/60):
        s=np.floor(np.arange(len(a))*f/30+ph+1e-9).astype(int); w=d[np.diff(s)==0].mean()
        if best is None or w<best[0]: best=(w,s-s[0])
    s=best[1]; m=s[-1]+1; n=n or m; c=np.bincount(s,minlength=m); g=np.stack([np.bincount(s,a[:,k],m)/c for k in range(3)],1)
    print("   repeats that change: %.4f, pixels %d, wanted %d"%(best[0],m,n)); return g[:n].astype(np.float32) if m>=n else np.r_[g,np.full((n-m,3),np.nan)].astype(np.float32)
def yuv(n):
    y,u,v=np.load(W+n+".yuv.npy").astype(np.float32).T; y=(y-16)*255/219; u=(u-128)*255/224; v=(v-128)*255/224
    return np.clip(np.stack([y+1.402*v,y-.344136*u-.714136*v,y+1.772*u],1),0,255)
P={}
def add(k,a,w,h):
    print(k,w,"x",h,a.shape,flush=True); P[k]=a[:w*h].reshape(h,w,3)
add("LOCK",png(D+"june_22_LOCK_version.png").reshape(-1,3),250,250); add("LOCK-video",place(r(O+"lock.rgb"),38,.35,62500),250,250); add("RELOCK",place(r(O+"relock.rgb"),38,.35,62500),250,250)
add("BRILL",png(D+"june_22_brill_composite.jpg").reshape(-1,3),1000,1000); add("BRILL-49999",place(r(O+"brill-49999-long.rgb"),38,.35,50000),1000,50)
add("BRINE",np.concatenate([place(r(C+f"brine/{i}.rgb"),55.5,-2.8,10000) for i in range(16)]),1000,160)
add("BROTHER",np.concatenate([first(r(S+f"brother-{i}.rgb"),23,None) for i in range(32)]),512,512)
add("CLEAN",np.concatenate([place(r(S+f"clean-{i}.rgb"),31,.35,32771) for i in range(8)]),512,512)
add("FOND",np.concatenate([first(r(S+f"fond-{i}.rgb"),4,5700) for i in range(8)]),200,228)
d=r(*[S+f"dual-{i}.rgb" for i in range(10)]); N=769*769; add("DUAL",d[np.minimum(np.arange(N)*2+1,len(d)-1)],769,769)
add("GOLDEN",r(O+"golden.rgb"),769,769); add("GOLDEN-2022",png(D+"june_22_GOLDEN_version.png").reshape(-1,3),769,769)
add("HARVEST",r(O+"harvest.rgb"),750,700)
t=np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")).astype(np.float32); t=np.where(t[...,3:]>0,t[...,:3],np.nan)
z=np.full((172,750,3),np.nan,np.float32); z[:,((np.arange(700)+.5)*750/700).astype(int)]=t; add("DEPTH",z.reshape(-1,3),750,172)
add("STEM",r(O+"stem.rgb"),1000,1000); add("BROAD",r(*[S+f"broad-{i}.rgb" for i in range(10)]),1000,1000)
add("JALVINSACH",r(O+"jalvinsach.rgb"),500,500); add("RAPID",r(O+"rapid.rgb"),500,500); add("DIAGONAL",r(O+"diagonal.rgb"),210,210)
for k,w,h in (("PORT",332,332),("RUN",449,449),("NODE",699,299),("CFO",365,271),("GEN",240,208)): add(k,first(yuv(k.lower()),25,w*h),w,h)
add("FORM",r(*[O+f"form-{i}.rgb" for i in range(3)]),1664,205)
# rough: numbered by saved frame
q=r(*[S+f"fend-{i}.rgb" for i in range(20)]); add("~FEND",q,297,len(q)//297)
add("~SLIM",np.concatenate([place(r(S+f"slim-{i}.rgb"),31.25,.35,22500) for i in range(4)]),300,300); add("~MOTH-0",r(S+"moth-0.rgb"),1000,1000)
for i in range(16): add(f"~LOCUS-{i}",r(S+f"locus-{i}.rgb"),786151,1)
for i in range(2): add(f"~BREADTH-{i}",r(S+f"breadth-{i}.rgb"),788571,1)
np.savez(sys.argv[1],**{k:np.where(np.isnan(v),-999,np.round(v)).astype(np.int16) for k,v in P.items()})
