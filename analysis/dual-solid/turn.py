"""Report only: thinning by direction of the surface, against the plain list of the same solid.  PYTHON -B turn.py WORK OLDWORK DATA NAME   Triangles more than 4 levels from the solid are left out."""
from work import *; from score import load, body; from scipy.spatial import cKDTree; import glob
W,O,data,name=sys.argv[1:5]; X=unit(tris(data) if os.path.isdir(data) else tris(W,data)); X=X[:body(X.mean(1),8)].mean(1); z=np.load(f"{O}/{name}.npz"); e=z["V"][z["F"]]; n=np.cross(e[:,2]-e[:,0],e[:,3]-e[:,1]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12; t=cKDTree(e.mean(1)); M=np.abs(n); g=np.where(M.max(1)>.94,M.argmax(1),np.where(M.min(1)<.34,3,4))
def table(u): d,i=t.query(u); ok=d*SIDE<4; return np.bincount(g[i][ok],minlength=5)
v,T,_=load(f"{O}/{name}@smooth-8.npz"); u=v[T].mean(1); p=table(u[:body(u,8)]); d=table(X)/p; print(name,"across axis 1, 2, 3, edge-like, corner-like\n   %-30s"%"DATA",d.round(3))
for f in sorted(glob.glob(f"{O}/{name}@smooth-8+*.npz")): v,T,_=load(f); u=v[T].mean(1); r=table(u[:body(u,8)])/p; print("   %-30s"%f.split("@")[1][:-4],r.round(3),"root mean square of ln: %.3f; after one common scale %.3f"%(np.sqrt((np.log(r/d)**2).mean()),np.log(r/d).std()))
