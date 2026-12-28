"""Descriptive: how fast the wave jumps, and the size of the handshake in FOLD.  python -B edges.py WORK > edges.txt   (needs separate.py)"""
import sys,numpy as np; from under_handshake import *
W=sys.argv[1]+"/"
def rise(x,j,lo,hi):     # samples from 10% to 90% of the jump lo -> hi (or back) around the sample j
    y=(x[j-60:j+61]-lo)/(hi-lo); y=y if y[90]>y[30] else 1-y; 
    if len(y)<121 or np.mean(y[:35])>.15 or np.mean(y[-35:])<.85: return None
    a=np.nonzero(y>.9)[0]; a=a[a>=20][0]; b=np.nonzero(y[:a]<.1)[0]; return a-b[-1] if len(b) else None
for nm in ("RAPID_start","RAPID_end"):
    x,H,B,Bm=np.load(W+nm+".npy"); jh=np.nonzero(H[1:]!=H[:-1])[0]; jb=np.nonzero(Bm[1:]!=Bm[:-1])[0]; o=[]
    for J in (jh,jb):
        r=[]
        for j in J:
            if j<70 or j>len(x)-70: continue
            u,v=np.median(x[j-50:j-20]),np.median(x[j+20:j+50])
            if .6<abs(u-v)<1.2: q=rise(x,j,min(u,v),max(u,v)); r+=[q] if q else []
        o.append(r)
    print("%s: time of a jump, 10 to 90%%, middle value: handshake %.2f ms (%d jumps), second sound %.2f ms (%d)"%(nm,np.median(o[0])/44.1,len(o[0]),np.median(o[1])/44.1,len(o[1])))
X=np.memmap(W+"fold.s16","i2","r")/32768.; h=hand(SR); a,b=36.788,36.838; st=np.sign(X[int(a*SR):int(b*SR)]); o,q=best(st,h); s0=int(a*SR)+o; print("FOLD end: the handshake's place %.4f s; size of the handshake in the wave (mean height with it up less with it down, halved) every 25 ms, and the spread left over:"%(s0/SR))
for t in np.arange(36.3,36.83,.025):
    i=np.arange(int(t*SR),int((t+.025)*SR)); y=h[np.clip(i-s0,0,len(h)-1)]; k=np.abs(y)>.5; x=X[i]
    if (y[k]>0).sum()>50 and (y[k]<0).sum()>50: u,v=x[k&(y>0)].mean(),x[k&(y<0)].mean(); print("   %.3f s: %+.2f, middle %+.2f, left over %.2f"%(t,(u-v)/2,(u+v)/2,np.std(x[k]-np.where(y[k]>0,u,v))))
