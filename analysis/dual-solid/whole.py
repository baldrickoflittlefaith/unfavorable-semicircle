"""W: corners rounded to whole levels, triangles with two equal corners left out.  PYTHON -B whole.py OLDWORK NAME   reads NAME@mode-depth.npz, writes NAME@mode-depth+whole.npz (and +random: as many left out at random)"""
from work import *; from score import stl
O,name=sys.argv[1:3]; rng=np.random.default_rng(0)
for m in ("smooth","sharp","blocks"):
    for D in (7,8,9):
        f=f"{O}/{name}@{m}-{D}.npz"
        if not os.path.exists(f): continue
        z=np.load(f); T=stl(z["L"],z["S"]); q=np.rint(level(z["V"].astype(float))).astype(np.int64); k=(q[:,0]+500)*4000000+(q[:,1]+500)*2000+q[:,2]+500; t=k[T]; ok=(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,2]!=t[:,0]); p=ok.reshape(-1,2).sum(1)
        print("%s %-9s %8d triangles, %8d stay (%.3f); squares with 0, 1, 2 left:"%(name,f"{m}-{D}",len(T),ok.sum(),ok.mean()),np.bincount(p,minlength=3)); V=unit(q.astype(float)).astype(np.float32); np.savez(f"{O}/{name}@{m}-{D}+whole.npz",V=V,L=T[ok].ravel(),S=np.full(ok.sum(),3,np.int32))
        if D==8: r=np.sort(rng.permutation(len(T))[:ok.sum()]); np.savez(f"{O}/{name}@{m}-{D}+random.npz",V=z["V"],L=T[r].ravel(),S=np.full(len(r),3,np.int32))
