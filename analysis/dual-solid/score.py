"""M2, M3: counts in the boxes.  PYTHON -B score.py WORK OLDWORK DATA NAME [TRUECHAIN_NPZ]    DATA: folder of the frame averages, or a list in WORK; NAME: the solid whose chains NAME@*.npz are compared"""
from work import *; import glob
np.set_printoptions(precision=3,suppress=True,linewidth=200)
def stl(L,S):
    a=np.r_[0,np.cumsum(S)[:-1]]; o=np.r_[0,np.cumsum(S-2)[:-1]]; T=np.zeros(((S-2).sum(),3),np.int32); T[o]=np.stack([L[a],L[a+1],L[a+2]],1)
    w=S>3; T[o[w]+1]=np.stack([L[a[w]+2],L[a[w]+3],L[a[w]]],1)
    for m in range(4,S.max()): w=S>m; T[o[w]+m-2]=np.stack([L[a[w]],L[a[w]+m-1],L[a[w]+m]],1)
    return T
def load(f): z=np.load(f); return z["V"],stl(z["L"],z["S"]),z["S"]
def body(u,D):
    """the list without its tail: up to the last triangle that is well inside box 7"""
    b=box(u,1)==7; i=np.nonzero(b&(np.abs(u-.5).min(1)>.01))[0]; return i.max()+1
def rmsln(a,b,w): ok=(b>=20); a=a[ok]/a[ok].sum(); q=b[ok]/b[ok].sum(); return np.sqrt((w[ok]*np.log(np.maximum(a,1e-9)/q)**2).sum()/w[ok].sum())
if __name__=="__main__":
    W,O,data,name=sys.argv[1:5]; U=unit(tris(data) if os.path.isdir(data) else tris(W,data)).mean(1); n=body(U,8); U=U[:n]; d8=np.bincount(box(U,1),minlength=8); d64=np.bincount(box(U,2),minlength=64); print(data if not os.path.isdir(data) else "DUAL",n,"triangles before the tail; boxes",d8,"halves",d8[:4].sum(),d8[4:].sum())
    z=np.load(f"{O}/{name}.npz"); V,F=z["V"],z["F"]; e=V[F]; a=np.linalg.norm(np.cross(e[:,2]-e[:,0],e[:,3]-e[:,1]),axis=1); u=e.mean(1); s64=np.bincount(box(u,2),a,minlength=64); s8=np.bincount(box(u,1),a,minlength=8); H=np.arange(64)>=32
    print("RIVAL spread by area: 64 boxes, miss in first half %.3f, second %.3f; share of the 8 boxes"%(rmsln(s64[~H],d64[~H],d64[~H]),rmsln(s64[H],d64[H],d64[H])),s8/s8.sum(),"data",d8/d8.sum()); R=[]
    for f in glob.glob(f"{O}/{name}@*.npz"):
        v,T,S=load(f); u=v[T].mean(1); k=body(u,8); u=u[:k]; c8=np.bincount(box(u,1),minlength=8); c64=np.bincount(box(u,2),minlength=64); R.append((abs(np.log(c8[:4].sum()/d8[:4].sum())),f.split("@")[1][:-4],len(T),(S==3).mean(),c8[:4].sum()/d8[:4].sum(),c8[4:].sum()/d8[4:].sum(),rmsln(c64[~H],d64[~H],d64[~H]),rmsln(c64[H],d64[H],d64[H]),c8/d8))
    print("%-30s %8s %6s | count / data: %6s %6s | 64 boxes, miss: %6s %6s | each of the 8"%("chain","all","three","first","second","first","second"))
    for r in sorted(R,key=lambda r:r[0]): print("%-30s %8d %6.3f |               %6.3f %6.3f |                 %6.3f %6.3f |"%r[1:8],r[8])
