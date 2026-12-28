import sys; o=sys.argv[1]
import numpy as np
from scipy.spatial import cKDTree
from collections import Counter
z=np.load(o+"/colour.npz"); C,N,V,cor=z["C"],z["N"],z["V"].astype(float),z["cor"]; rng=np.random.default_rng(0)
def cca(a,b):
    a=a-a.mean(0);b=b-b.mean(0); q1=np.linalg.qr(a)[0];q2=np.linalg.qr(b)[0]; return np.linalg.svd(q1.T@q2)[1][:3]
sq=lambda x:(lambda y:np.c_[y,y**2,y[:,[0]]*y[:,1:],y[:,[1]]*y[:,2:]])((x-x.mean(0))/x.std(0))
print("pair: corners, canonical correlations | with squares, shuffled max of the first | median distance in j of corners within 5 in i, random")
for i in range(6):
    for j in range(i+1,6):
        m=(N[i]>0)&(N[j]>0); a,b=C[i][m],C[j][m]; s=max(cca(sq(a),sq(b[rng.permutation(len(b))]))[0] for _ in range(200)); s0=max(cca(a,b[rng.permutation(len(b))])[0] for _ in range(200)); p=cKDTree(a).query_pairs(4,output_type="ndarray"); r=rng.integers(0,len(a),(20000,2)); print(i+1,j+1,m.sum(),cca(a,b).round(3),"max by chance",round(s0,3),"|",cca(sq(a),sq(b)).round(3),"chance",round(s,3),"|",np.median(np.linalg.norm(b[p[:,0]]-b[p[:,1]],axis=1)).round(1),np.median(np.linalg.norm(b[r[:,0]]-b[r[:,1]],axis=1)).round(1))
val=np.bincount(cor,minlength=len(V))
for k in range(6):
    m=N[k]>0; G=np.c_[sq(V[m]),val[m]]; s=max(cca(G,C[k][m][rng.permutation(m.sum())])[0] for _ in range(200)); t=cKDTree(V); p=t.query_pairs(1.01,output_type="ndarray"); p=p[m[p[:,0]]&m[p[:,1]]]; r=rng.integers(0,m.sum(),(20000,2)); x=C[k][m]; print("round",k+1,"position from grid place and number of squares:",cca(G,C[k][m])[0].round(3),"chance",round(s,3),"; grid neighbours apart",np.median(np.linalg.norm(C[k][p[:,0]]-C[k][p[:,1]],axis=1)).round(1),"any two",np.median(np.linalg.norm(x[r[:,0]]-x[r[:,1]],axis=1)).round(1))
m=(N[0]>1)&(N[5]>1); a,b=C[0][m],C[5][m]; A=np.c_[a,np.ones(len(a))]; M=np.linalg.lstsq(A,b,rcond=None)[0]; e=b-A@M; print("rounds 1 -> 6:",m.sum(),"corners; map",M.round(3).tolist(),"residual spread along its own axes",np.sqrt(np.linalg.eigvalsh(np.cov(e.T))).round(1),"spread of round 6",np.sqrt(np.linalg.eigvalsh(np.cov(b.T))).round(1)); w,v=np.linalg.eigh(np.cov(e.T)); print("axes of the residual",v.T.round(3).tolist()); w2,v2=np.linalg.eigh(np.cov(b.T)); print("axes of round 6",v2.T.round(3).tolist()); w3,v3=np.linalg.eigh(np.cov(a.T)); print("axes of round 1",v3.T.round(3).tolist(),np.sqrt(w3).round(1))
n=np.linalg.norm(e,axis=1); print("length left: hist per 4",np.histogram(n,np.arange(0,60,4))[0].tolist())
