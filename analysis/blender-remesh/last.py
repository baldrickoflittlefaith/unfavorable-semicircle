"""Third addition, exploring only."""
import sys; sys.path[:0]=["analysis/blender-remesh","analysis/point-order"]
from inner import *
print("\nTHIRD ADDITION"); c,s=CUBE["locus-piece"]; L=orient((load("locus-piece")@frame("locus-piece").T-(np.array(c)-s/2))/s,*WAY["locus-piece"])-.58/s
def lat(U,ns): return " ".join("%d:%s"%(n,"/".join("%.3f"%abs(np.exp(2j*np.pi*n*U[:,a]).mean()) for a in range(3))) for n in ns)
def near(U): f=U*32%1; return float(((f<.1)|(f>.9)).any(1).mean())
print("repeats, boxes to a side: strength along the three directions"); print("LOCUS",lat(L,(31,32,33,63,64,65,127,128,129,255,256)),"| near walls of 32 boxes %.3f"%near(L))
for n in ("dual","fend-rest"): c2,s2=CUBE[n]; print(n,lat(orient((load(n)-(np.array(c2)-s2/2))/s2,*WAY[n]),(32,64,127,128,129,255,256)))
for sn,f in R.SHAPES.items():
    bx=R.bounds(f)
    for mode in ("blocks","smooth"):
        V,F,_=R.remesh(f,7,mode,box=bx); U=R.onfaces(V,F,262050)
        for bl in ((0,.25) if mode=="smooth" else (.25,)): inner(U+np.random.default_rng(1).normal(0,bl/s,U.shape),s,"%s %s, depth 7, blur %.2f"%(sn,mode,bl))
        C=np.random.default_rng(1).normal(0,.5/s,V[F].mean(1).shape)+V[F].mean(1); X=U+np.random.default_rng(1).normal(0,.5/s,U.shape); print("      blur 0.5: random on faces",lat(X,(32,64,128)),"near walls %.3f"%near(X),"| face centres",lat(C,(32,64,128)))
