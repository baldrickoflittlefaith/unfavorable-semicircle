"""Exact edges of the parts, in ticks.  python -B edges.py WORK > edges.txt  (after separate.py)"""
import sys,json,numpy as np
W=sys.argv[1]+"/"; r=np.load(W+"r.npy").astype(int); F=json.load(open(W+"jclock.json"))["clock"]; n=len(r); v=np.fromfile(W+"jv.f4","f4")
def runs(a,b,k=60):
    s=np.abs(r[a:b])!=1; o=[]; 
    # change points between one-sound (|r|=1) and other
    c=np.r_[0,np.cumsum(s)]; m=(c[k:]-c[:-k])/k
    st=None
    for i in np.nonzero(np.diff((m>.5).astype(int)))[0]: o.append(a+i+k//2)
    return o
for a,b in ((0,30000),(84000,85500),(3293000,3295000),(3453000,3455000),(6662500,6665000),(6864000,6867000),(7598000,7601500),(7747000,7779775)): print(a,b,runs(a,b)[:30])
print("start:"," ".join(map(str,r[:80]))); 
i=np.nonzero(np.abs(v)>.3)[0]; print("first tick with sound",i[0],"last",i[-1],"of",n)
nz=np.nonzero(r)[0]; print(nz[:5],nz[-5:])
# five heights in the parts at the start and end
for a,b in ((900,5850),(5850,23400),(7749450,7772400),(7772850,7776900),(6663600,6666300),(6666300,6672000)): print(a,b,{k:round(float(np.mean(r[a:b]==k)),3) for k in range(-2,3)})
# start part against end part and against everything: product likeness of parity-free values
from scipy.signal import fftconvolve
x=r[2000:23000].astype(float); y=r[7740000:n].astype(float); c=fftconvolve(y,x[::-1],"valid"); print("start in end", c.max()/np.sqrt((x@x)*(y[c.argmax():c.argmax()+len(x)]@y[c.argmax():c.argmax()+len(x)])),7740000+c.argmax()-2000)
