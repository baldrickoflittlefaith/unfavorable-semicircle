import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
Y=np.load(o+"/yuv.npy"); M=np.array([[1.164,0,1.596],[1.164,-.392,-.813],[1.164,2.017,0]]); RGB=(Y-[16,128,128])@M.T; X=rounds(unwaved(RGB)).astype("f4")
# misaligned rows as the comparison: same choice, chance pairs
import itertools
ed=np.r_[0,.5,1,1.5,2,3,4,5,6,8,10,12,14,16,18,20,22,24,26,30,35,40,50,300]; rng=np.random.default_rng(1); a,b=rng.integers(0,P,(2,1000000)); den=lambda d:(lambda h:h/h.sum())(np.histogram(d,ed)[0]+.5)
f0=np.stack([den(np.linalg.norm(X[k,a]-X[k,b],axis=1)) for k in range(6)])
p=np.load(o+"/pairs.npy"); a,b=p[:,0].astype(int),p[:,1].astype(int); q=np.linalg.norm(X[:,a]-X[:,b],axis=2); lag=b-a
f1=[]
for k in range(6): f1.append(den(q[k][(np.delete(q,k,0)<3).sum(0)>=3]))
f1=np.stack(f1); L=np.log(f1/f0); s=np.stack([L[k][np.clip(np.searchsorted(ed,q[k],side="right")-1,0,len(ed)-2)] for k in range(6)])
h=np.arange(0,40,1.)
for nm,m in (("lag<=6",lag<=6),("lag 7-120",(lag>6)&(lag<=120)),("lag>120",lag>120)):
    H=np.zeros(39,int)
    for k in range(6): u=(s.sum(0)-s[k]>12)&m; H+=np.histogram(q[k][u],h)[0]
    print(nm,"held-out distance per level:",H.tolist())
for k in range(6): u=(s.sum(0)-s[k]>12)&(lag>12); print("round",k+1,np.histogram(q[k][u],np.arange(0,40,2))[0].tolist())
np.save(o+"/rgb.npy",RGB)
