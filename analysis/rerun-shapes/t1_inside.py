"""Test 1c: points inside the closed solid that is made from the points themselves.   $P $R/t1_inside.py > $R/t1c.txt"""
import os,sys; O=os.environ["OLDWORK"]; sys.path.insert(0,"analysis/dual-solid"); sys.argv[1:]=[O+"/dualfaces"]
from solid import *; from scipy.spatial import cKDTree
def inside(T):
    X,org,d,N=field(T.reshape(-1,3),1.5,log=False); V,F=nets(X,org); del X; e=V[F]; c=e.mean(1); n=np.cross(e[:,2]-e[:,0],e[:,3]-e[:,1]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; m=T.mean(1); r,i=cKDTree(c).query(m); s=((m-c[i])*n[i]).sum(1); return ((s<0)&(r>5)).mean(),((s>0)&(r>5)).mean(),r,s
rng=np.random.default_rng(3); D=tris(O+"/dualfaces"); B=np.load(O+"/dualsolid/ctlB.npy").astype(float)
for nme,T in (("DUAL",D),("CONTROL B",B)):
    for sh in (0,.01,.03,.05):
        Y=T.copy(); w=rng.random(len(T))<sh; L=np.clip(np.round((T.mean(1)[:,2]-16)/22),0,3); Y[w,:,2]+=22*np.where(L[w]>0,-1,1)[:,None]; a,b,r,s=inside(Y); print(f"{nme}, {sh:.0%} moved one layer by us: over 5 levels inside {100*a:.3f}%, outside {100*b:.3f}%",f"| of the moved ones inside {100*((s<0)&(r>5))[w].mean():.1f}%, outside {100*((s>0)&(r>5))[w].mean():.1f}%" if sh else "",flush=True)
