import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
from scipy.spatial import cKDTree
F=np.load(o+"/rgb.npy"); cl=np.load(o+"/cl.npy"); X=rounds(F); K=rounds(cl[:,None])[:,:,0]==0; rng=np.random.default_rng(3); v=rng.normal(size=(10,3)); v*=rng.uniform(4,7,10)[:,None]/np.linalg.norm(v,axis=1)[:,None]
c=K[0]&K[5]; A,B=X[5][c],X[0][c]; f=turn(A,B); r=B-f(A); print("TEST 12: places clean in rounds 1 and 6:",c.sum(),"distance quantiles 10 25 50 75 90",np.quantile(np.linalg.norm(r,axis=1),[.1,.25,.5,.75,.9]).round(1))
for _ in range(10): n=np.linalg.norm(B-f(A),axis=1); k=n<np.quantile(n,.6); f=turn(A[k],B[k])
print("   refitted on the best 60%:",np.quantile(np.linalg.norm(B-f(A),axis=1),[.1,.25,.5,.75,.9]).round(1))
D=np.c_[A,np.ones(len(A))]; k=np.ones(len(A),bool)
for _ in range(10): M=np.linalg.lstsq(D[k],B[k],rcond=None)[0]; n=np.linalg.norm(B-D@M,axis=1); k=n<np.quantile(n,.6)
print("   any linear map:",np.quantile(n,[.1,.25,.5,.75,.9]).round(1)); print(M.round(3).tolist(), "singular values",np.linalg.svd(M[:3])[1].round(3))
X6=f(X[5])
print("TEST 5b: share with a partner within 1, 2, 3 levels | control")
for i in range(6):
    for j in range(6):
        if i==j: continue
        a=(X[i] if i<5 else X6)[K[i]]; b=(X[j] if j<5 else X6)[K[j]]; d=cKDTree(b).query(a)[0]; cc=np.mean([[(cKDTree(b+u).query(a)[0]<z).mean() for z in (1,2,3)] for u in v],0); print(i+1,j+1,[round(float((d<z).mean()),2) for z in (1,2,3)],"|",cc.round(2))
