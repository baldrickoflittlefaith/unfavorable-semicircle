"""Does RATE's picture hold one large capital letter?   PY -B analysis/mnat-round15/rate_letter.py > analysis/mnat-round15/rate_letter.txt    (marks in CHECKS.txt, 2)"""
import numpy as np,glob; from PIL import Image,ImageDraw,ImageFont; from scipy import ndimage as nd
Z=np.load("analysis/shared-sources/set.npz"); N=128; F=np.fft.rfft2; I=lambda a:np.fft.irfft2(a,s=(2*N,2*N))
font=lambda n:glob.glob(f"/usr/share/fonts/**/{n}.ttf",recursive=True)[0]
clean=lambda a:(lambda b:(b-b.mean())/b.std())((lambda c:c-nd.gaussian_filter(c,20))(nd.gaussian_filter(np.asarray(a,float),1)))
def glyph(ch,f,h):
    g=ImageFont.truetype(f,200); im=Image.new("L",(500,400)); ImageDraw.Draw(im).text((100,60),ch,fill=255,font=g); a=np.asarray(im.crop(im.getbbox())); w=max(3,round(a.shape[1]*h/a.shape[0])); 
    return None if w>N else np.asarray(Image.fromarray(a).resize((w,h),Image.LANCZOS),float)/255
A=(np.add.outer(np.arange(N)//8,np.arange(N)//8)%2).astype(float)
def bank(fonts,heights):
    B=[]
    for f in fonts:
        for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            for h in heights:
                g=glyph(ch,f,h)
                if g is None: continue
                p=np.zeros((N+40,)*2)[:max(N,h+40),:max(N,g.shape[1]+40)]; q=np.zeros((h+40,g.shape[1]+40)); q[20:20+h,20:20+g.shape[1]]=g; q=nd.gaussian_filter(q,1); q-=nd.gaussian_filter(q,20,mode="constant"); B.append((ch,h,g.shape,q))
    return B
def pad(a): b=np.zeros((2*N,2*N)); b[:a.shape[0],:a.shape[1]]=a; return b
B=bank([font("LiberationSerif-Regular"),font("LiberationSerif-Bold"),font("LiberationSans-Regular"),font("LiberationSans-Bold")],(20,27,36,48,62,80,100,118))
FQ=np.stack([F(pad(b[3][:2*N,:2*N])).astype(np.complex64) for b in B]); FQ2=np.stack([F(pad(b[3][:2*N,:2*N]**2)).astype(np.complex64) for b in B])
def held(P,big=0):
    "best template on the light squares; likeness on the dark ones"
    X=F(pad(P*A)).astype(np.complex64); M=F(pad(A)).astype(np.complex64); best=(0,); s=(P*A).std()
    for i,(ch,h,(gh,gw),q) in enumerate(B):
        if h<big: continue
        c=I(X*FQ[i].conj()); e=I(M*FQ2[i].conj()); y=np.r_[np.arange(-20,N-gh-20+1)]; x=np.r_[np.arange(-20,N-gw-20+1)]; r=c[np.ix_(y%(2*N),x%(2*N))]/np.sqrt(np.maximum(e[np.ix_(y%(2*N),x%(2*N))],1e-9)*((P*A)**2).sum()); j=np.unravel_index(np.abs(r).argmax(),r.shape)
        if abs(r[j])>abs(best[0]): best=(r[j],i,y[j[0]],x[j[1]])
    r,i,y,x=best; q=B[i][3]; T=np.zeros((N+400,)*2); T[200+y:200+y+q.shape[0],200+x:200+x+q.shape[1]]=q; T=T[200:200+N,200:200+N]; k=A==0; a,b=P[k],T[k]; v=((a-a.mean())*(b-b.mean())).mean()/a.std()/b.std()*np.sign(r); return v,abs(r),B[i][0],B[i][1],"light" if r>0 else "dark"
R=clean(Z["SN RATE"].mean(2)); rng=np.random.default_rng(0)
def phases(P): f=F(P[:N,:N].astype(float)) if 0 else np.fft.rfft2(P); w=np.fft.rfft2(rng.normal(size=P.shape)); q=np.fft.irfft2(np.abs(f)*w/np.abs(w),s=P.shape); return (q-q.mean())/q.std()
real=held(R); print("RATE: held-out likeness %.3f, chosen on %.3f, letter %s, height %d, %s"%real,flush=True)
n1=np.array([held(phases(R))[0] for _ in range(100)]); print(f"random phases, 100: middle {np.median(n1):.3f}, 95% {np.quantile(n1,.95):.3f}, 99% {np.quantile(n1,.99):.3f}, highest {n1.max():.3f}; at or above RATE {(n1>=real[0]).sum()}",flush=True)
n2=[]
for k in Z.files:
    a=Z[k].astype(float).mean(2)
    if k=="SN RATE" or min(a.shape)<N: continue
    m=min(a.shape); a=a[:m,:m]; n2.append((held(clean(np.asarray(Image.fromarray(a.astype(np.float32)).resize((N,N),Image.BOX))))[0],k))
n2.sort(reverse=True); print(f"other pictures, {len(n2)}: highest {[(round(v,3),k) for v,k in n2[:5]]}; at or above RATE {sum(v>=real[0] for v,_ in n2)}",flush=True)
lim=max(np.quantile(n1,.99),np.quantile([v for v,_ in n2],.99)); print(f"limit {lim:.3f}; limit by random phases alone {np.quantile(n1,.99):.3f}")
G=[font("DejaVuSerif"),font("DejaVuSans-Bold")]
for s in(.05,.1,.2,.4):
    v=[]; right=0
    for i in range(40):
        while True:
            ch="ABCDEFGHIJKLMNOPQRSTUVWXYZ"[rng.integers(26)]; g=glyph(ch,G[i%2],int(rng.integers(40,119)))
            if g is not None: break
        y,x=rng.integers(0,N-g.shape[0]+1),rng.integers(0,N-g.shape[1]+1); T=np.zeros((N,N)); T[y:y+g.shape[0],x:x+g.shape[1]]=g; T=clean(T)*(1 if i%4<2 else -1); h=held(clean(phases(R)*np.sqrt(1-s)+T*np.sqrt(s))) if 0 else held((lambda q:(q-q.mean())/q.std())(phases(R)*np.sqrt(1-s)+T*np.sqrt(s))); v.append(h[0]); right+=h[2]==ch
    v=np.array(v); print(f"planted letters, {int(s*100)}% of the variance: above the limit {(v>lim).sum()} of 40, above random phases {(v>np.quantile(n1,.99)).sum()}, right letter {right}, middle likeness {np.median(v):.3f}, lowest tenth {np.quantile(v,.1):.3f}",flush=True)

big=held(R,62); m1=np.array([held(phases(R),62)[0] for _ in range(100)]); m2=[held(clean(np.asarray(Image.fromarray(Z[k].astype(np.float32).mean(2)[:min(Z[k].shape[:2]),:min(Z[k].shape[:2])]).resize((N,N),Image.BOX))),62)[0] for k in Z.files if k!="SN RATE" and min(Z[k].shape[:2])>=N]; print(f"ADDED AFTER A TRIAL RUN: only letters 62 to 118 high. RATE {big[0]:.3f} ({big[2]}, {big[3]} high); random phases middle {np.median(m1):.3f}, 99% {np.quantile(m1,.99):.3f}; other pictures at or above RATE {sum(v>=big[0] for v in m2)} of {len(m2)}")
