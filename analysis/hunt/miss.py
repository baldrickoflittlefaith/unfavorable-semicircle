import sys,numpy as np,collections as C
z=np.load(sys.argv[1]+"/pictures/tab.npz",allow_pickle=True); g=lambda k:z[k]
u=np.ones(len(z["ch"]),bool); u&=z["season"]>0; g=lambda k:z[k]; se=g("season"); ch=g("ch"); t=g("t").astype(float); rgb=g("rgb").astype(int); dx,dy=g("dx"),g("dy")
s=se.astype(int); print("u dtype",g("u").dtype,"season values",sorted(set(s.tolist()))[:4],"...")
i9=np.flatnonzero((s==9)&u); w=(rgb[i9]>250).all(1); print("season 9",len(i9),"white",w.sum(),"depth range",z["depth"][i9][w].min(),z["depth"][i9][w].max(),"white 0/1",C.Counter(ch[i9][w].tolist()),"distinct dots",len({(dx[i],dy[i]) for i in i9[w]}))
# white videos: uniform dot cell x 2 characters. distinct kept D of K cells -> true draws N = ln(1-D/K)/ln(1-1/K)
xs=dx[i9][w];ys=dy[i9][w]; print("dot range",xs.min(),xs.max(),ys.min(),ys.max())
D=w.sum()
for K in(2*50*50,2*48*48): N=np.log(1-D/K)/np.log(1-1/K); print("cells",K,"kept",D,"true draws",round(N),"missing",round(N-D))
d=np.diff(t[i9]); d=d[(d>=0)]; print("gap seconds histogram season 9",sorted(C.Counter(np.minimum(d,60).astype(int).tolist()).items()))
from itertools import combinations
for k in sorted(set(s[u].tolist())):
    i=np.flatnonzero((s==k)&u); n=len(i)
    if n<200: continue
    c=C.Counter(map(tuple,np.c_[rgb[i],dx[i],dy[i]].tolist())); p=sum(v*(v-1)//2 for v in c.values()); print("season",k,n,"same-picture pairs",p,"distinct colours",len({tuple(x) for x in rgb[i].tolist()}))
# where the gaps fall: steady stretches only
T=np.sort(t[np.flatnonzero(s==9)]); d=np.diff(T); q=d[d<40]; print("median",np.median(q),"share within 2 s of median",np.mean(abs(q-np.median(q))<=2),"gaps 1.7-2.5x median",np.sum((q>1.7*np.median(q))&(q<2.5*np.median(q))),"long gaps >=40",np.sum(d>=40))
