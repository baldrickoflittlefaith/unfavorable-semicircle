import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
from scipy.spatial import cKDTree
X=rounds(unwaved(np.load(o+"/yuv.npy"))); X[:,:,1:]*=1.0
def flat(X,ks): return np.concatenate([X[k] for k in ks],1)
rs=np.array([3,4,5,6,8,10,12,14,16,18,20,24,28,32,36,40])
for ks in ((0,),(1,),(0,1),(0,1,2),(0,1,2,3,4),(0,1,2,3,4,5),(0,5)):
    Z=flat(X,ks); C=np.concatenate([np.roll(X[k],1000*i,0) for i,k in enumerate(ks)],1); m=rs[rs<=(20 if len(ks)<3 else 40)]
    t=cKDTree(Z); c=cKDTree(C); a=(t.count_neighbors(t,m)-P)/2; b=(c.count_neighbors(c,m)-P)/2; e=a-b; print("rounds",[k+1 for k in ks]); print("  r",m.tolist()); print("  true",a.astype(int).tolist()); print("  ctrl",b.astype(int).tolist()); print("  slope",(np.diff(np.log(np.maximum(e,1)))/np.diff(np.log(m))).round(1).tolist())
# nearest partner of each place in 18 numbers
Z=flat(X,range(6)); d,i=cKDTree(Z).query(Z,k=4); print("nearest partner rms per round, quantiles",(np.quantile(d[:,1],[.05,.25,.5,.75])/6**.5).round(1)); lag=np.abs(i[:,1]-np.arange(P)); ok=d[:,1]<14; print(ok.sum(),"with partner under 14; lag quantiles",np.quantile(lag[ok],[.1,.25,.5,.75,.9]))
