"""Shared by the LOYAL programs: the quarter, held pictures, made weaves, sum and difference.  Run from the project folder."""
import numpy as np, glob
from PIL import Image
from scipy.ndimage import gaussian_filter, gaussian_filter1d
Image.MAX_IMAGE_PIXELS=None
L=np.fromfile("viewer/composites/one-offs/loyal.rgb",np.uint8).reshape(-1,3)[1:].reshape(256,256,3).astype(np.float32)
Q=L[:128,:128]
def held():
    "name -> picture; every picture of known width (analysis/shared-sources/set.npz), lost pixels filled from their neighbors"
    Z=np.load("analysis/shared-sources/set.npz"); o={}
    for k in Z.files:
        a=Z[k].astype(np.float32); m=(a[...,:1]>=0).astype(np.float32); a=np.where(m>0,a,0)
        if m.mean()<1: b=gaussian_filter(a,(1,1,0))/np.maximum(gaussian_filter(m,(1,1,0)),1e-3); a=np.where(m>0,a,b)
        o[k]=a
    return o
def docs(least=128,most=1000):
    "pictures of the community wiki, reduced so that the shorter side is at most `most`"
    o={}
    for f in sorted(glob.glob("sources/community-wiki/docs/*")):
        if not f.lower().endswith((".png",".jpg",".jpeg",".webp",".gif")): continue
        try: im=Image.open(f); im.seek(0); im=im.convert("RGB")
        except Exception: continue
        if min(im.size)<least or im.width*im.height>1.2e8: continue
        s=most/min(im.size)
        if s<1: im=im.resize((round(im.width*s),round(im.height*s)),Image.BOX)
        if max(im.size)>3*most: continue
        a=np.asarray(im)
        if a.std()>=8: o["wiki: "+f.split("/")[-1]]=a
    return o
def sharpen(c,rng):
    s=float(rng.uniform(.5,2)); k=float(rng.uniform(.5,4)); n=int(rng.integers(5,61))
    for _ in range(n):
        d=np.clip(c+k*(c-gaussian_filter(c,(s,s,0))),0,255)
        if np.abs(d-c).max()<.5: break
        c=d
    return d
def rows(P,rng):
    "a random piece of 128 x 128 of a random picture, at 1 to 1/3 of its size, any orientation; at least some detail"
    ks=list(P)
    while 1:
        k=ks[rng.integers(len(ks))]; a=P[k]; f=int(min(rng.integers(1,4),min(a.shape[:2])//128))
        if f<1: continue
        y,x=rng.integers(0,a.shape[0]-128*f+1),rng.integers(0,a.shape[1]-128*f+1); c=a[y:y+128*f,x:x+128*f].reshape(128,f,128,f,3).astype(np.float32).mean((1,3))
        if rng.random()<.5: c=c[:,::-1]
        c=c.astype(np.float32)
        if c.std()>15 and np.abs(np.diff(c,axis=1)).mean()>2: return k,c
def make(kind,P,rng):
    "(woven and sharpened piece, true even picture, true odd picture)"
    k,a=rows(P,rng)
    if kind=="two":
        while 1:
            j,b=rows(P,rng)
            if j!=k: break
        k=k+" + "+j
    elif kind=="tints": b=np.clip(a*rng.uniform(.4,1.6,3)+rng.uniform(-40,40,3),0,255).astype(np.float32); a=np.clip(a*rng.uniform(.4,1.6,3)+rng.uniform(-40,40,3),0,255).astype(np.float32)
    elif kind=="fields": b=np.roll(a,int(rng.integers(1,9))*int(rng.choice([-1,1])),1); b=(b+np.roll(b,1,0))/2
    w=np.empty_like(a); w[::2]=a[::2]; w[1::2]=b[1::2]; return sharpen(w,rng),a,b,k
def near(a,d): u,v=a[:-d]-a.mean((0,1)),a[d:]-a.mean((0,1)); return float(np.mean((u*v).mean((0,1))/(a.var((0,1))+1)))
def like(a): return np.array([((a<=8)|(a>=247)).mean(),near(a,1),near(a,2)])
def UV(a,s=2.):
    "sum and difference of the two kinds of row, smoothed downwards"
    a=a-a.mean((0,1)); g=(1-2*(np.arange(len(a))%2))[:,None,None].astype(np.float32); return gaussian_filter1d(a,s,axis=0),gaussian_filter1d(a*g,s,axis=0)
W=np.hanning(34)[1:-1][None,:,None]
def spec(u):
    u=u[2:-2:4]; return np.array([np.fft.rfft((u[:,i:i+32]-u[:,i:i+32].mean(1,keepdims=True))*W,axis=1)[:,1:16] for i in range(2,95,15)])  # windows x rows x bins x colors
def canon(x,y):
    "first canonical coherence of two sets of complex vectors"
    x,y=x.reshape(-1,3),y.reshape(-1,3); r=lambda m:m+np.eye(3)*(np.trace(m).real/300+1e-6)
    xx,yy,xy=r(x.conj().T@x),r(y.conj().T@y),x.conj().T@y; i=lambda m:np.linalg.inv(np.linalg.cholesky(m)); return np.linalg.svd(i(xx)@xy@i(yy).conj().T,compute_uv=False)[0]
def shared(a):
    "H in 5 bands of sideways fineness, and the same with the rows of the difference moved"
    u,v=(spec(t) for t in UV(a)); n=u.shape[1]; h=np.array([canon(u[:,:,b],v[:,:,b]) for b in range(15)]); l=np.mean([[canon(u[:,:,b],np.roll(v,m,1)[:,:,b]) for b in range(15)] for m in (n//4,n//2,3*n//4)],0)
    return h.reshape(5,3).mean(1),l.reshape(5,3).mean(1)
