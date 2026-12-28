"""Does something in LOCK's file return every 13 blocks? Marks in CHECKS.txt.   python -I -B thirteen.py WORKFOLDER > thirteen.txt    WORKFOLDER: lock.f32 and the two compiled C files"""
import sys, os, numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+"/../numbered-files"]
os.environ["NUMBA_CACHE_DIR"]=sys.argv[1]
from common import *; import lib
W=sys.argv[1]; x=np.memmap(W+"/lock.f32","<f4","r").reshape(-1,2)[:,1]; T=B/48000
def comb(y,ms):
    """the search of numbered-files with frames of ms milliseconds; best three lengths, in seconds"""
    R=lib.track(np.asarray(y,"f4"),int(round(48000*ms/10))); out=[]
    for i,nm in enumerate(("click","level","spectrum","gap")):
        best=None
        for share in (.01,.001):
            q=lib.comb(R[i],share,1,30)
            if q is None: continue
            j=int(q[5].argmax()); best=max(best or (0,),(float(q[5][j]),q[1][j]*ms/1000))
        if best and len(best)>1: out.append("%s %.4f s = %.3f blocks (score %.1f)"%(nm,best[1],best[1]/T,best[0]))
    return "; ".join(out)
a=np.array(x[800*48000:1050*48000]); s=int(900*48000); one=np.array(x[s:s+int(np.ceil(B))+2]); t=np.arange(int(B*1015))%B; same=np.interp(t,np.arange(len(one)),one).astype("f4")
print("one block %.7f s; 13 blocks %.6f s; 6.5 blocks %.6f s; bytes in 13 blocks %d"%(T,13*T,6.5*T,13*33))
for ms in (10,9.7,10.3):
    f=T*1000/ms; near=sorted((abs(k*f-round(k*f)),k) for k in range(1,16))[0]; print(f"frames of {ms} ms: one block {f:.4f} frames; nearest to a whole number: {near[1]} blocks, {near[1]*T:.4f} s"); print("   LOCK, 800 to 1,050 s:",comb(a,ms)); print("   one held block repeated by us:",comb(same,ms),flush=True)
c,q=heard(W+"/lock.f32"); k=np.flatnonzero(c); at=(15*P+k*B)/48000; g=np.diff(k); print("longest stretch without any change from 800 to 1,050 s:",max(int(k[i+1]-k[i]) for i in range(len(k)-1) if at[i]>=800 and at[i+1]<=1060),"blocks")
b=np.array([x[int(870*48000+i*B):][:11815] for i in range(700)],float); print("likeness of a block to the next one, 870 to 1,042 s: lowest %.4f, middle %.4f"%((r:=np.array([np.corrcoef(b[i],b[i+1])[0,1] for i in range(699)])).min(),np.median(r)))
for nm,w in (("all, from block 140 on",k[(k>=140)&(k<6463)]),("800 to 1,050 s",k[(at>=800)&(at<=1050)])): z=abs(np.exp(2j*np.pi*w/13).sum())**2/len(w); print(f"changes by remainder of 13, {nm}: {np.bincount(w%13,minlength=13).tolist()}, Rayleigh p {np.exp(-z):.2f}")
from math import gcd
print("record lengths up to 4,096 whose laying on pieces of 33 bytes returns after exactly 13 pieces:",[r for r in range(1,4097) if r//gcd(r,33)==13],"| after 12.99 to 13.01 pieces, whole records:",[r for r in range(1,4097) if any(abs(n*r/33-13)<=.01 for n in range(1,430))])
