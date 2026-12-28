"""Second addition: is LOCUS sorted inside its 4.94 boxes, as the faces of a depth 7 mesh would be?"""
import sys; sys.path[:0]=["analysis/blender-remesh","analysis/point-order"]
import contextlib,io
from score import *; from faces import listing
with contextlib.redirect_stdout(io.StringIO()): from walls import wall
def inner(U,side,name):
    N=len(U); u=U*32; f=u-np.floor(u); far=(np.minimum(f,1-f)*side/32).min(1)>.6; k=morton(U,5); r=np.random.default_rng(0); g=np.nonzero(far)[0]; g=g[np.argsort(k[g],kind="stable")]; kk=k[g]
    i=r.integers(0,len(g),600000); lo=np.searchsorted(kk,kk[i],"left"); hi=np.searchsorted(kk,kk[i],"right"); j=(lo+r.random(len(i))*(hi-lo)).astype(int); a,b=np.minimum(g[i],g[j]),np.maximum(g[i],g[j]); ok=a!=b; a,b=a[ok],b[ok]; out=[]
    for z in (listing(U*2**6,6),listing(U*2**7,7),morton(U,6),morton(U,7)): d=z[a]!=z[b]; out.append((z[a][d]>z[b][d]).mean())
    s=np.linspace(0,N-1,min(N,100000)).astype(int); I=pairs(len(s)); print("%-34s inside one box: table depth 6 %.3f, depth 7 %.3f; plain boxes 6 %.3f, 7 %.3f | whole shape: walls model %.4f, table 7 %.4f, plain 5 %.4f | gap in time between two points of one box, share of all: %.4f | filled boxes %d"%(name,*out,bad(wall(U[s]*32,5,.6/(side/32)),I),bad(listing(U[s]*128,7),I),bad(morton(U[s],5),I),np.median(b-a)/N,len(np.unique(k))),flush=True)
c,s=CUBE["locus-piece"]; inner(orient((load("locus-piece")@frame("locus-piece").T-(np.array(c)-s/2))/s,*WAY["locus-piece"])-.58/s,s,"LOCUS")
for sn,f in R.SHAPES.items():
    bx=R.bounds(f)
    for D in (5,7):
        V,F,_=R.remesh(f,D,"smooth",box=bx); U=R.onfaces(V,F,262050)
        for bl in (.5,1): inner(U+np.random.default_rng(1).normal(0,bl/s,U.shape),s,"%s, depth %d, blur %.1f"%(sn,D,bl))
