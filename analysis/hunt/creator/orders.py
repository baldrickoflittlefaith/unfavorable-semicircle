# is there a picture under other pixel orders? z of products of whitened increments for vertical neighbours; chance ~ N(0,1) under no structure
import numpy as np,sys,math
sys.path.insert(0,'WORK_FOLDER/hunt/creator')
from lib import *
P='PROJECT_FOLDER/viewer/composites/one-offs/'
Q={n:np.fromfile(P+n+'.rgb',np.uint8).reshape(-1,3).astype(float) for n in 'fold lanyard delock lone wingset retio love recover upright per quot hull crem crimp redloc bring diagonal rate resqen limit-short loyal lock brill-49999-long max-tend holdout'.split()}
for s in by:
    if len(by[s])>90: Q[f's{s}']=np.array([[int(r[k] or 0) for k in 'rgb'] for r in by[s]],float)
tries=0
def white(a):
    y=a-a.mean(0); y=y.sum(1); 
    r=np.argsort(np.argsort(y,kind='stable'))  # rank transform limits outliers
    y=r/len(r)-.5; k=9; pad=np.pad(y,k//2,mode='reflect'); y=y-np.convolve(pad,np.ones(k)/k,'valid'); return y/(y.std()+1e-12)
def pairs(name,n,w):
    i=np.arange(n); r=i//w; c=i%w
    if name=='raster': j=i+w
    elif name=='serp': j=(r+1)*w+(w-1-c)          # boustrophedon
    elif name=='diag':                              # zig-zag / plain anti-diagonal scan of a w-wide square
        return D(w,n)
    elif name=='spiral': return SP(w,n)
    else: j=i
    ok=(j<n)&(j-i>8); return i[ok],j[ok]
def nb(order,w,n):  # order: (r,c) of i-th pixel in w x w
    idx=-np.ones((w,w),int); idx[order[:,0],order[:,1]]=np.arange(len(order)); a=np.r_[idx[1:].ravel(),idx[:,1:].ravel()]; b=np.r_[idx[:-1].ravel(),idx[:,:-1].ravel()]
    lo,hi=np.minimum(a,b),np.maximum(a,b); ok=(lo>=0)&(hi<n)&(hi-lo>8); return lo[ok],hi[ok]
def D(w,n,zig=False):
    g=[(r,s-r) for s in range(2*w-1) for r in (range(max(0,s-w+1),min(w,s+1)) if not(zig and s%2) else reversed(range(max(0,s-w+1),min(w,s+1))))]; return nb(np.array(g),w,n)
def SP(w,n,inout=False):
    m=np.arange(w*w).reshape(w,w); o=[]
    while m.size: o+=list(m[0]); m=np.rot90(m[1:])
    o=np.array(o); 
    if inout:o=o[::-1]
    return nb(np.c_[o//w,o%w],w,n)
def HB(w,n):
    def d2xy(N,d):
        t=d;x=y=0;s=1
        while s<N:
            rx=1&(t//2);ry=1&(t^rx)
            if ry==0:
                if rx==1:x=s-1-x;y=s-1-y
                x,y=y,x
            x+=s*rx;y+=s*ry;t//=4;s*=2
        return y,x
    return nb(np.array([d2xy(w,d) for d in range(min(n,w*w))]),w,n)
for n,a in Q.items():
    N=len(a); 
    if len(np.unique(a,axis=0))<3: print(n,'constant'); continue
    y=white(a); res=[]
    def z(pr,lab):
        global tries
        i,j=pr
        if len(i)<20:return
        tries+=1; p=y[i]*y[j]; res.append((p.sum()/math.sqrt(len(i)),lab))
    for w in range(9,min(N//3,1200)):
        z(pairs('raster',N,w),f'rows {w}'); z(pairs('serp',N,w),f'serpentine {w}')
    s=math.isqrt(N)
    for w in {s-1,s,s+1}:
        if 6<w<=400: z(D(w,N),f'diagonal {w}'); z(D(w,N,True),f'zigzag {w}'); z(SP(w,N),f'spiral-in {w}'); z(SP(w,N,True),f'spiral-out {w}')
    h=1
    while h*h<N:h*=2
    if h<=256: z(HB(h,N),f'hilbert {h}')
    if h//2>4: z(HB(h//2,N),f'hilbert {h//2}')
    res.sort(reverse=True); print(n,N,[(round(float(a_),1),l) for a_,l in res[:3]],'| best other:',[(round(float(a_),1),l) for a_,l in res if not l.startswith('rows')][:2],flush=True)
print('tries',tries,'expected max |z| ~',round(math.sqrt(2*math.log(tries)),1))
