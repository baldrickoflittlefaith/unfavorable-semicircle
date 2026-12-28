"Is the olive/dark red edge (and orange/red) flat? For squares of green and red, the blue level that sorts them best.   python -B analysis/golden-stripes/edge.py PICS.npz"
from common import *
M=D[Y][:,1152-XS]; ok=(Y<364)[:,None]&(lab>0); X=M[ok]; t=np.isin(lab[ok],(2,4))
print("green | red | places | blue level that sorts best | share right | flat rule says 160-(green-red)/2")
for g0 in range(160,241,8):
    for r0 in range(8,128,12):
        z=(X[:,1]>=g0)&(X[:,1]<g0+8)&(X[:,0]>=r0)&(X[:,0]<r0+12); a=t[z]; b=X[z,2]
        if min(a.sum(),(~a).sum())<8: continue
        lv=np.arange(60,125); s=np.array([((b>=v)==a).mean() for v in lv]); w=lv[s==s.max()].mean(); f=160-(X[z,1].mean()-X[z,0].mean())/2; print("%d-%d | %d-%d | %4d | %5.1f | %.3f | %5.1f | off by %+.1f"%(g0,g0+7,r0,r0+11,z.sum(),w,s.max(),f,w-f))
