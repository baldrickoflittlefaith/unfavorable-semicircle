"""Counts again where the solid is whole.  PYTHON -B lost.py WORK OLDWORK DATA NAME"""
from work import *; from score import load, body; from scipy.spatial import cKDTree; import glob
W,O,data,name=sys.argv[1:5]; u=unit(tris(data) if os.path.isdir(data) else tris(W,data)).mean(1); u=u[:body(u,8)]; z=np.load(f"{O}/{name}.npz"); e=z["V"][z["F"]]; c=e.mean(1); n=np.cross(e[:,2]-e[:,0],e[:,3]-e[:,1]); d,i=cKDTree(c).query(u); out=(d*SIDE>3)&(((u-c[i])*n[i]).sum(1)>0); b=box(u,2); N=np.bincount(b,minlength=64); bad=np.bincount(b[out],minlength=64)/np.maximum(N,1); ok=(bad<=.05)&(N>=20)
print(name,"outside by over 3 levels %.4f; small boxes kept %d of %d, with %.3f of the triangles"%(out.mean(),ok.sum(),(N>=20).sum(),N[ok].sum()/N.sum()))
A=np.bincount(box(c,2),np.linalg.norm(n,axis=1),minlength=64); H=np.arange(64)>=32
def m(x,k): a=x[k]/x[k].sum(); q=N[k]/N[k].sum(); return np.sqrt((N[k]*np.log(a/q)**2).sum()/N[k].sum())
print("   %-28s miss %.3f %.3f"%("by area",m(A,ok&~H),m(A,ok&H)))
for f in sorted(glob.glob(f"{O}/{name}@smooth-8*.npz")): v,T,_=load(f); x=v[T].mean(1); x=np.bincount(box(x[:body(x,8)],2),minlength=64); print("   %-28s miss %.3f %.3f | count / data %.3f %.3f"%(f.split("@")[1][:-4],m(x,ok&~H),m(x,ok&H),x[ok&~H].sum()/N[ok&~H].sum(),x[ok&H].sum()/N[ok&H].sum()))
