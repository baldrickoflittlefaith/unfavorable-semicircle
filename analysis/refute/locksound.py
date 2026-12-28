"""R2. LOCK's left channel against program files, own code. Prints scores and public names only."""
import numpy as np,sys,os
from scipy.signal import fftconvolve
from numpy.lib.stride_tricks import sliding_window_view
S='scratch/'
x=np.memmap(S+'lockright/work/LOCK.f32',np.float32,'r')[::2].astype(np.float32); FS=48000
rng=np.random.default_rng(7); N=2048
print('samples',len(x),'seconds',round(len(x)/FS,1))
cs=np.concatenate([[0],np.cumsum(x,dtype=np.float64)])
def bins(step,phase):          # mean of the sound in cells of `step` samples
    n=int((len(x)-phase)/step)-1; e=phase+step*np.arange(n+1); i=np.floor(e).astype(int); f=e-i
    c=cs[i]+f*x[np.minimum(i,len(x)-1)]; return np.diff(c)/step
def test(name,data,step,played,draws=80):
    """data: bytes reversed. For each window: best place in the binned sound (whole of LOCK), 4 phases."""
    P=[np.diff(bins(step,step*k/4)) for k in range(4)]; sd=[]
    for p in P:
        c1=np.concatenate([[0],np.cumsum(p)]); c2=np.concatenate([[0],np.cumsum(p*p)]); n=N-1
        sd.append(np.sqrt(np.maximum(c2[n:]-c2[:-n]-(c1[n:]-c1[:-n])**2/n,1e-12)))
    at=[];sc=[];dull=0;keep=[]
    for s in rng.integers(0,played-N,draws):
        w=np.diff(data[s:s+N].astype(np.float64)); w-=w.mean(); e=np.sqrt((w*w).sum())
        if (np.diff(data[s:s+N])!=0).mean()<.3: dull+=1; continue
        b=max(((lambda r:(r.max(),r.argmax()+k/4))(fftconvolve(P[k],w[::-1],'valid')/sd[k]/e) for k in range(4)))
        at.append((b[1]-s)); sc.append(b[0]); keep.append((w,e,s))
    at=np.array(at); sc=np.array(sc); med=max(at,key=lambda a:(abs(at-a)<=2).sum()); on=abs(at-med)<=2
    # ADDED after the first run (it missed the 70% asked: 66% for DOOM3.exe): the windows off the line, scored AT the place of the line, against 400 random places
    a=[];z=[]
    for (w,e,s),o in zip(keep,on):
        if o: continue
        at_=lambda c,k:float((P[k][c:c+N-1]*w).sum()/sd[k][c]/e) if 0<=c<len(sd[k]) else 0
        a.append(max(at_(int(med+s)+j,k) for j in (-2,-1,0,1,2) for k in range(4))); z.append(np.sort([max(at_(c+j,k) for j in (-2,-1,0,1,2) for k in range(4)) for c in rng.integers(0,len(sd[0])-5,400)])[-4])
    a,z=np.array(a),np.array(z)
    if len(a): print(f"   off the line {len(a)}: at the line's own place {np.sum(a>z)} score above 99% of random places; their median there {np.median(a):.2f}")
    print(f"{name:34s} step {step:.4f} windows {len(at)} (nearly constant, left out: {dull}) | on one line within 2 bytes: {on.sum()} = {on.mean():.0%} | median score on line {np.median(sc[on]):.2f}, off {np.median(sc[~on]) if (~on).any() else 0:.2f} | line at {med*step/FS:.2f} s",flush=True)
rd=lambda p:np.fromfile(p,np.uint8)[::-1]
D3=rd(S+'lockright/work/DOOM3.exe'); test('DOOM3.exe 1.3.1',D3,32.697826,2410000)
test('  same, not reversed',D3[::-1].copy(),32.697826,2410000,40)
hs=S+'lockico/hs/'
for f in sorted(os.listdir(hs)):
    if f in ('7234.exe','8311.exe','8416.exe','9166.exe','9554.exe','9786.exe'):
        d=rd(hs+f); test('Hearthstone build '+f[:-4],d[395213 if len(d)==11631664 else 380000:],32.0,2470000,40 if f!='9166.exe' else 80)
