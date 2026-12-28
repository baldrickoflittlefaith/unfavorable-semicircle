"""Question 3, fourth round.  PYTHONPATH=analysis/small-picture-leads python -B loyal_last.py PICS.npz > loyal_last.txt"""
import sys, io
from loyal_lines import *
from scipy.fft import rfft2,irfft2
from scipy.ndimage import convolve
def G(a,B=16):
    h,w=a.shape[0]//B*B,a.shape[1]//B*B; m=np.stack([a[:h,:w][k::4].reshape(h//B,B//4,w//B,B,3).mean((1,3)).reshape(-1,3) for k in range(4)],1); m=(m-m.mean(0))/(m.std(0)+1e-6); c=lambda i,j:(m[:,i]*m[:,j]).mean(); return (c(0,2)+c(1,3))/2-(c(0,1)+c(1,2)+c(2,3)+c(0,3))/4
def tt(a): t,_,s=lines(a+1e-3*rng.normal(size=a.shape)); return float(np.max(np.where(s>=7,abs(t),0)))
Q=q["top left"]; T,g0=tt(Q),G(Q); P={k:clean(k) for k in ("LOCK","RUN","CLEAN","BROAD","NODE")}; P["HARVEST bottom"]=clean("HARVEST")[330:626,:630]; V=[]
for i in range(1200):
    a=P[list(P)[i%6]]; y,x=rng.integers(0,a.shape[0]-128),rng.integers(0,a.shape[1]-128); c=a[y:y+128,x:x+128].astype(np.float32); kind=int(rng.integers(5))
    if kind==1: c=np.clip(c+rng.normal(0,20,c.shape),0,255)
    if kind==2: c=np.repeat(c[:64],2,0); c=(c+np.roll(c,1,0))/2
    if kind==3: f=io.BytesIO(); Image.fromarray(c.astype(np.uint8)).save(f,"JPEG",quality=int(rng.integers(20,91)),subsampling=2); c=np.asarray(Image.open(f)).astype(np.float32)
    s=float(rng.uniform(.5,2)); k=float(rng.uniform(.5,4)); n=int(rng.integers(5,61)); up=rng.random()<.3; ker=np.array([[-1,-1,-1],[-1,16,-1],[-1,-1,-1]])[...,None]/8
    for _ in range(n): c=np.clip(convolve(c,ker) if kind==4 else c+k*(c-gaussian_filter(c,(s,0 if up else s,0))),0,255)
    c=c.astype(np.float32); V.append((tt(c),G(c),kind))
V=np.array(V); print("(d) top left: t %.2f, G %.3f. rival 1,200: t 99%% %.1f, highest %.1f; G 99%% %.2f, highest %.2f; reach t %.4f, reach G %.4f, both %d"%(T,g0,np.quantile(V[:,0],.99),V[:,0].max(),np.quantile(V[:,1],.99),V[:,1].max(),(V[:,0]>=T).mean(),(V[:,1]>=g0).mean(),((V[:,0]>=T)&(V[:,1]>=g0)).sum()))
def groups(a,fit,test):
    d=a[::2].mean(1)-a[1::2].mean(1); w=d[fit].mean(0); r=d[test].reshape(-1,2,3).mean(1)@w; return int((r>0).sum()),len(r)
s=slice
for n,v in q.items(): print("(e)",n,"rows 0-63 to 64-127 and back:",groups(v,s(0,32),s(32,64)),groups(v,s(32,64),s(0,32)),"| within the upper and the lower pattern:",[groups(v,s(a,a+16),s(b,b+16)) for a,b in ((0,16),(16,0),(32,48),(48,32))])
f=lambda a:np.stack([a.mean(2),a[...,0]-a[...,2],a[...,1]-(a[...,0]+a[...,2])/2],2)
def best(h,b):
    "highest likeness of h laid on b, overlap of at least half"
    h=f(h); b=f(b); h=h-h.mean((0,1)); b=b-b.mean((0,1)); s=(h.shape[0]+b.shape[0],h.shape[1]+b.shape[1]); r=[]
    one=irfft2(rfft2(np.ones(b.shape[:2]),s)*np.conj(rfft2(np.ones(h.shape[:2]),s)),s)
    for c in range(3):
        n=irfft2(rfft2(b[...,c],s)*np.conj(rfft2(h[...,c],s)),s); eb=irfft2(rfft2(b[...,c]**2,s)*np.conj(rfft2(np.ones(h.shape[:2]),s)),s); eh=irfft2(rfft2(np.ones(b.shape[:2]),s)*np.conj(rfft2(h[...,c]**2,s)),s); r.append(n/np.sqrt(np.maximum(eb,1)*np.maximum(eh,1)))
    m=np.where(one>h.shape[0]*h.shape[1]/2,np.mean(r,0),-1); k=np.unravel_index(m.argmax(),m.shape); return float(m.max()),tuple(int(v) for v in k)
S={"other half":None}
for k,v in q.items():
    if k!="top left": S["LOYAL "+k]=v; S["LOYAL "+k+", even rows"]=v[::2]; S["LOYAL "+k+", odd rows"]=v[1::2]
for k in Z.files:
    if k.startswith("~LOCUS") or k.startswith("~BREADTH"): continue
    v=clean(k).astype(np.float32)
    if min(v.shape[:2])>=50: S[k]=v; S[k+", every second row"]=v[::2]
for nm,h,o in (("even",Q[::2],Q[1::2]),("odd",Q[1::2],Q[::2])):
    S["other half"]=o; R=[]
    for k,v in S.items(): b,at=best(h,v); l=max(best(x,v)[0] for x in (h[::-1],h[:,::-1],h[rng.permutation(64)])); R.append((b-l,b,l,k,at))
    R.sort(reverse=True); print("(f) half of the",nm,"rows: best",[(k,"%.2f"%b,"luck %.2f"%l,at) for _,b,l,k,at in R[:4]],"other half %.2f, luck %.2f"%next((b,l) for _,b,l,k,at in R if k=="other half"))
