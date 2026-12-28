"""lead_mirror.py D-1.5.npz : the lead's own check of DUAL's symmetry, by distance between surfaces and not by overlap, without the first program's code.
Said beforehand: 6,000 points drawn evenly on the surface are mirrored in a plane; the middle distance to the surface, over the shape's radius, is made as small as possible over
1,500 directions of the plane, the best 40 then improved (direction and place). SYMMETRICAL if below 0.02. Two shapes made from DUAL itself (ours): one half and its mirror image (must
pass), the same with one side's outer quarter cut off (reach). The same search with a turn in place of the mirror is not tested."""
import sys,numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import minimize
z=np.load(sys.argv[1]); V=z["V"].astype(float); F=z["F"].astype(int); rng=np.random.default_rng(1)
def sample(V,F,n):
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; A=np.linalg.norm(np.cross(b-a,c-a),axis=1); k=rng.choice(len(F),n,p=A/A.sum()); u,v=rng.random((2,n,1)); m=u+v>1; u=np.where(m,1-u,u); v=np.where(m,1-v,v); return a[k]+u*(b[k]-a[k])+v*(c[k]-a[k])
def search(P,name):
    c=P.mean(0); P=P-c; r=np.sqrt((P**2).sum(1).mean()); P=P/r; T=cKDTree(P); Q=P[rng.choice(len(P),6000,replace=False)]
    def cost(n,d,Q=Q): n=n/np.linalg.norm(n); return np.median(T.query(Q-2*((Q@n)-d)[:,None]*n)[0])
    i=np.arange(1500)+.5; t=np.arccos(1-i/1500); f=np.pi*(1+5**.5)*i; N=np.c_[np.sin(t)*np.cos(f),np.sin(t)*np.sin(f),np.cos(t)]; s=np.array([cost(n,0,Q[:1500]) for n in N]); best=(9,)
    for k in np.argsort(s)[:40]:
        for d in (-.15,0,.15):
            q=minimize(lambda x:cost(x[:3],x[3],Q[:2000]),np.r_[N[k],d],method="Nelder-Mead",options=dict(maxiter=120,xatol=1e-3,fatol=1e-4)); v=cost(q.x[:3],q.x[3])
            if v<best[0]: best=(v,q.x[:3]/np.linalg.norm(q.x[:3]),q.x[3])
    print("%-44s best mirror %.4f of the radius | middle of all directions %.4f | mirror normal %s place %.2f"%(name,best[0],np.median(s),np.round(best[1],2),best[2]),flush=True)
P=sample(V,F,60000); search(P,"DUAL")
c=P.mean(0); n=np.array([.36,.48,.8]); h=P[(P-c)@n>0]; m=h-2*((h-c)@n)[:,None]*n; search(np.r_[h,m],"ours: one half and its mirror image")
e=np.array([.8,-.6,0]); b=m[(m-c)@e<np.quantile((m-c)@e,.75)]; search(np.r_[h,b],"ours: the same, a quarter of one side cut")
