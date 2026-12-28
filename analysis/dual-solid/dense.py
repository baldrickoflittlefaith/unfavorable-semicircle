"""Where does DUAL hold more triangles than the solid's area accounts for?  PYTHON -B dense.py WORK OLDWORK DATA NAME"""
from work import *; from scipy.spatial import cKDTree
W,O,data,name=sys.argv[1:5]; T=unit(tris(data) if os.path.isdir(data) else tris(W,data)); u=T.mean(1); z=np.load(f"{O}/{name}.npz"); e=z["V"][z["F"]]; a=np.linalg.norm(np.cross(e[:,2]-e[:,0],e[:,3]-e[:,1]),axis=1)/2*SIDE**2; c=e.mean(1); d,_=cKDTree(c).query(u); d*=SIDE
n=np.bincount(box(u,3),minlength=512); A=np.bincount(box(c,3),a,minlength=512); D=np.bincount(box(u,3),d**2,minlength=512); ok=A>150; r=n/np.maximum(A,1); print(name,"triangles a square level, boxes of 31 levels: 5/25/50/75/95%",np.quantile(r[ok],[.05,.25,.5,.75,.95]).round(2)); t=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)/2*SIDE**2; s=((T-np.roll(T,-1,1))**2).sum(2).mean(1)*SIDE**2
S=np.bincount(box(u,3),s,minlength=512)/np.maximum(n,1); print("box (first, second, third axis; 0-7) | triangles | area | ratio | rms distance | mean squared side")
for k in np.argsort(-n+1.8*A)[:12]: print("  ",[sum((k>>(3*i+2-x)&1)<<i for i in range(3)) for x in range(3)],n[k],round(A[k]),r[k].round(2),np.sqrt(D[k]/max(n[k],1)).round(2),S[k].round(2))
print("   all: mean squared side %.2f, ratio %.2f"%(s.mean(),n.sum()/A.sum()))
