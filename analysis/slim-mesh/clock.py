import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
X=rounds(unwaved(np.load(o+"/rgb.npy"))); lab=np.load(o+"/lab.npy"); n=np.bincount(lab,minlength=P); ok=np.where(n[lab]>=3)[0]
from collections import defaultdict
g=defaultdict(list)
for x in ok: g[lab[x]].append(x)
e=np.full((6,P),np.nan)
for v in g.values():
    v=np.array(v)
    for k in range(6):
        for i,x in enumerate(v): e[k,x]=np.median(np.linalg.norm(X[k,np.delete(v,i)]-X[k,x],axis=1))
e=np.log1p(e.ravel()); np.save(o+"/err.npy",e); t=np.where(~np.isnan(e))[0]; y=e[t]; y=y-y.mean(); rng=np.random.default_rng(0)
def F(t,y,T): c=np.bincount(t%T,minlength=T); m=np.bincount(t%T,y,T); k=c>0; return ((m[k]**2/c[k]).sum()/k.sum())/y.var()
for nm,u in (("joined",t),("inside each video",t%21600)):
    s=np.array([F(u,y,T) for T in range(2,481)]); z=(s-1)*np.sqrt(np.arange(2,481)/2); print(nm,"best periods (period, ratio, units)",[(int(i)+2,s[i].round(2),z[i].round(1)) for i in np.argsort(-z)[:14]])
s=np.array([F(t,rng.permutation(y),T) for T in range(2,481)]); print("shuffled, highest units",((s-1)*np.sqrt(np.arange(2,481)/2)).max().round(1))
for T in (4,8,16): print(T,[round(float(np.expm1(e[t][t%T==m].mean())),2) for m in range(T)])
# correlation of the error at every distance in frames, for long periods
E=np.zeros(6*P); E[t]=y; W=np.zeros(6*P); W[t]=1; f=lambda a:np.fft.rfft(a,2**18); ac=np.fft.irfft(abs(f(E))**2)[:80000]/np.maximum(np.fft.irfft(abs(f(W))**2)[:80000],1)/y.var()
i=np.argsort(-ac[1:75000])[:20]+1; print("distances with the most alike error",[(int(k),round(float(ac[k]),3)) for k in i]); print("typical size",ac[1000:75000].std().round(4), "first ten",ac[1:11].round(3), "at whole rounds",[ac[k*P].round(3) for k in range(1,6)])
