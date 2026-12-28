"""1d: do LOCK's and RELOCK's dots follow one running .NET or glibc generator?  By picture pixel.  Planted: 2, 4 and 5 numbers a pixel, seen where LOCK's are."""
import sys; sys.path.insert(0,"analysis/mnat-round3"); from triples import *
z=np.load("analysis/hunt/kept/creator/dots.npz"); px=np.floor(np.arange(49342)*19/15+.35).astype(int); N=62500; an=lambda v,ok:np.where(ok,e(v),0)
def cen(F): return np.array([np.where(np.abs(f)>0,f-f[np.abs(f)>0].mean(),0) for f in F])
for nm in ("lock","relock"):
    pos,dep=z[nm+"_pos"],z[nm+"_dep"]; ok=dep>=(20 if nm=="lock" else 40); X=np.full(N,-1.); Y=X.copy(); X[px[ok]]=pos[ok]%50; Y[px[ok]]=pos[ok]//50; have=X>=0; print(nm,"dots",int(ok.sum()))
    if nm=="lock":
        for d in (2,4,5): u=(run(31337+d,N*d)/M).astype(float).reshape(N,d); search(cen([an((np.floor(u[:,0]*50)+.5)/50,have),an((np.floor(u[:,1]*50)+.5)/50,have)]),f"planted {d}",["column","row"])
    search(cen([an((X+.5)/50,have),an((Y+.5)/50,have)]),nm,["column","row"])
