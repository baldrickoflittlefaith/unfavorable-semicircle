"""Question 1: are the rows of RAPID's bar in a picture held here, number by number?  python -B rapid_source.py > rapid_source.txt"""
import numpy as np, glob
from PIL import Image
from scipy.fft import rfft,irfft
Image.MAX_IMAGE_PIXELS=None
R=np.fromfile("viewer/composites/one-offs/rapid.rgb",np.uint8).reshape(-1,3)[1:].reshape(500,500,3)[...,0].astype(np.float32); C=76; N=1<<21; rng=np.random.default_rng(5)
rows=[r for r in range(23) if (R[r,:C]<250).sum()>=25]
def bgr(x,p):
    y=x.copy(); k=np.arange(p,C-2,3); y[k],y[k+2]=x[k+2].copy(),x[k].copy(); return y
Q=[]; lab=[]
for r in rows:
    p=(1-r)%3; x=R[r,:C]
    for n,q in (("RGB",x),("BGR",bgr(x,p)),("back",x[::-1]),("back BGR",bgr(x,p)[::-1])): Q.append(q); lab.append((r,n))
src=[(f,None) for f in sorted(glob.glob("viewer/composites/one-offs/*.rgb")+glob.glob("viewer/composites/series/*.rgb"))]+[(f,1) for f in sorted(glob.glob("sources/community-wiki/docs/*")) if f.lower().endswith((".png",".jpg",".jpeg",".gif"))]
def load(f,im):
    if im is None: return np.fromfile(f,np.uint8)
    try: a=np.asarray(Image.open(f).convert("RGB")); return a.reshape(-1)
    except Exception: return None
def search(x,F,e):
    "best place per query by mean square; whole stream in blocks"
    best=np.full(len(e),1e9); at=np.zeros(len(e),int)
    for a in range(0,max(len(x)-C,1),N-C):
        b=x[a:a+N].astype(np.float32); m=len(b)-C+1
        if m<1: continue
        c=np.r_[0,np.cumsum(b.astype(np.float64)**2)]; s=c[C:]-c[:-C]; X=rfft(b,N)
        for i in range(len(e)):
            d=(s-2*irfft(X*np.conj(F[i]),N)[:m]+e[i])/C; k=int(d.argmin())
            if d[k]<best[i]: best[i]=d[k]; at[i]=a+k
    return best,at
# planted rows
D=[load(*src[i]) for i in rng.permutation(len(src)) if src[i][0]!="viewer/composites/one-offs/rapid.rgb"][:14] if False else None
pl=[]
for i in rng.permutation(len(src)):
    if len(pl)==10: break
    x=load(*src[i])
    if x is None or len(x)<1e5: continue
    k=int(rng.integers(len(x)-C)); q=x[k:k+C].astype(np.float32)
    if q.std()<15: continue
    pl.append((src[i][0],k)); Q.append(np.clip(q+rng.integers(-1,2,C),0,255).astype(np.float32)); lab.append((-len(pl),"planted"))
Q=np.array(Q); F=rfft(Q,N,axis=1); e=(Q.astype(np.float64)**2).sum(1); res=[]; tot=0
for f,im in src:
    if f.endswith("one-offs/rapid.rgb") or "RAPID" in f.upper(): continue
    x=load(f,im)
    if x is None: print("not read:",f); continue
    tot+=len(x); b,at=search(x,F,e)
    res.append((f,b,at))
print("files",len(res),"numbers %.0f million"%(tot/1e6),"rows",rows)
S=np.array([b for _,b,_ in res]); mad=lambda i,j:None
for i,(r,n) in enumerate(lab):
    o=np.argsort(S[:,i])[:3]; print(r,n,"best (root mean square, file, place):",[(round(float(np.sqrt(max(S[j,i],0))),1),res[j][0].split("/")[-1],int(res[j][2][i])) for j in o], pl[-r-1] if r<0 else "")
k=["RGB","BGR","back","back BGR"]
for n in k:
    I=[i for i,l in enumerate(lab) if l[1]==n]; c=(np.sqrt(np.maximum(S[:,I],0))<8).sum(1); j=int(c.argmax()); print(n,"rows under 8 levels in one file: most %d of %d, in %s; median best %.1f"%(c[j],len(I),res[j][0],np.median(np.sqrt(np.maximum(S[:,I].min(0),0)))))
