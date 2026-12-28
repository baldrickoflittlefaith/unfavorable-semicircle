"""First addition, c and d: the face table on LOCUS, DUAL and FEND at other depths, and what blur would hide."""
import sys; sys.path[:0]=["analysis/blender-remesh","analysis/point-order"]
from score import *; from faces import listing
def table(U,D,I,pl=(0,1,2)): return bad(listing(U*2**D,D,pl),I)
if __name__=="__main__":
    for n,sh,Ds in (("locus-piece",-.58/158.1,range(5,10)),("dual",0,range(6,11)),("fend-rest",0,range(6,11))):
        c,s=CUBE[n]; U=orient((load(n)@frame(n).T-(np.array(c)-s/2))/s,*WAY[n])+sh; N=len(U); U=U[np.linspace(0,N-1,150000).astype(int)]; I=pairs(len(U)); print(n,"plain boxes %.4f"%bad(morton(U,9),I)); r=[]
        for D in Ds: r.append((table(U,D,I),D)); print("   depth %d (box %.2f levels): table %.4f"%(D,s/2**D,r[-1][0]),flush=True)
        b,D=min(r); print("   best depth",D,"| other plane orders",[("".join("123"[z] for z in p),round(table(U,D,I,p),4)) for p in itertools.permutations(range(3)) if p!=(0,1,2)]); print("   moved half a finest box, both ways, along each direction:",[round(table(U+z*np.eye(3)[a]/2**D/2,D,I),4) for a in range(3) for z in (-1,1)],flush=True)
    print("\nWHAT BLUR HIDES: random points on faces, cube 251.3 levels")
    for sn,f in R.SHAPES.items():
        bx=R.bounds(f)
        for D in (6,7,8) if sn=="pushed-out drawing" else (7,):
            V,F,_=R.remesh(f,D,"smooth",box=bx); U=R.onfaces(V,F,300000)
            for bl in (0,.5,1,2):
                X=U+np.random.default_rng(1).normal(0,bl,U.shape)/251.3; o=score(X,D); I=pairs(len(X)); t=o["tail"]; print("   %-20s depth %d blur %.1f: plain %.4f, table at that depth %.4f | tail %s"%(sn,D,bl,o["box"],table(X,D,I),"%.2f%%, table %.3f, 2637 %.3f v %.3f"%(100*o["share"],o["table"],o.get("2637",np.nan),o.get("2367",np.nan)) if t else "none"),flush=True)
