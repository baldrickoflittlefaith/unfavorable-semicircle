"Check 1 and the first mark of check 2. python -B analysis/sn-dithering/levels.py"
from load import *
from palette import PAL,win48
from scipy.ndimage import gaussian_filter
def grain(r,s=2.5):
    r=r.astype(float);w=gaussian_filter(np.ones(r.shape),s,mode="constant");d=r-gaussian_filter(r,s,mode="constant")/w
    c=lambda a,b:np.corrcoef(a.ravel(),b.ravel())[0,1];return c(d[:,1:],d[:,:-1]),c(d[1:],d[:-1]),c(d[1:,1:],d[:-1,:-1])
rng=np.random.default_rng(4)
if __name__=="__main__":
  for n,d in S.items():
    r=d["red"];c=np.bincount(r.ravel(),minlength=39);o=np.argsort(-c);k=int(np.searchsorted(np.cumsum(c[o])/r.size,.95))+1
    print(f"== {n} {r.shape}: {(c>0).sum()} heights used; {k} of them hold 95%\n   red counts by height: "+" ".join(f"{i}:{v}" for i,v in enumerate(c) if v))
    for m,x in (("red",r),("green is 0",d["g0"]),("blue is 0",d["b0"])):
        if x.std()>0:print(f"   grain, {m}: across %.3f, down %.3f, slant %.3f"%grain(x),f"| mean {x.mean():.4f}", "| shuffled: %.3f %.3f %.3f"%grain(rng.permutation(x.ravel()).reshape(x.shape)))
        else:print("  ",m,"is the same everywhere:",x.flat[0])
    for m,x in (("green",d["G"]),("blue",d["B"])):
        e=np.bincount(x[x>=0],minlength=39);print(f"   exact {m}: {(x>=0).mean():.3f} of pixels; "+" ".join(f"{i}:{v}" for i,v in enumerate(e) if v))
    m=(d["G"]>=0)&(d["B"]>=0);q=np.stack([r[m],d["G"][m],d["B"][m]],1);u,e=np.unique(q,axis=0,return_counts=True);t=np.argsort(-e)[:16]
    print(f"   all three exact: {m.sum()} pixels, {len(u)} colours; commonest "+"  ".join(f"{tuple(np.rint(u[i]*255/38).astype(int).tolist())}:{e[i]}" for i in t))
    for p,v in PAL.items():
        v=np.rint(v*38/255).astype(int);fit=lambda q:(np.abs(q[:,None]-v[None]).max(2).min(1)<=1).mean();z=rng.integers(0,39,(4000,3));print(f"      palette {p}: {fit(q):.3f}, random colours {fit(z):.3f}",end="")
    print()
