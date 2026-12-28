"""Every output order against the marks in CHECKS.txt, and the three videos through the same scores. Run from the project folder."""
import sys; sys.path[:0]=["analysis/blender-remesh","analysis/point-order"]
import warnings; warnings.filterwarnings("ignore")
from cube import *; from faces import CUBE
import remesh as R
PLACE={(p,q):4*p+i for p,l in enumerate(((0,1,2,3),(0,2,1,3),(0,1,2,3))) for i,q in enumerate(l)}   # plane, quadrant (slower direction first) -> place in the table's round
def tail(U):
    N=len(U); k=morton(U,1); g=50; m=np.array([np.bincount(k[i:i+g],minlength=8).argmax() for i in range(0,N-g+1,g)]); top=m.max(); c=np.r_[0,np.nonzero(np.diff(m))[0]+1,len(m)]
    runs=[(b-a,b) for a,b in zip(c[:-1],c[1:]) if m[a]==top]; e=max(runs)[1]      # end of the longest run of the last big box
    if e>=len(m) or not (m[e:]<top).any(): return None
    t0=e*g; return (t0,"".join(str(x) for z,x in enumerate(m[e:]) if z==0 or x!=m[e+z-1])) if N-t0>=.002*N else None
def score(U,D,shift=0):
    U=U+shift; N=len(U); I=pairs(N); out={"n":N,"box":bad(morton(U,8),I),"boxD":bad(morton(U,D),I)}; t=tail(U); out["tail"]=t
    if t:
        T=U[t[0]:]-.5; near=np.abs(T).argmin(1); b=(T>0).astype(int); oth=np.array([[1,2],[0,2],[0,1]])[near]; i=np.arange(len(T)); q=2*b[i,oth[:,0]]+b[i,oth[:,1]]
        # table: plane 0 -> 4567 (0 1 2 3), plane 1 -> 2637 (first direction fastest), plane 2 -> 1357
        pl=np.array([[PLACE[p,z] for z in range(4)] for p in range(3)])[near,q]; J=pairs(len(T)); x,y=pl[J[0]],pl[J[1]]; d=x!=y; out["table"]=float((x[d]>y[d]).mean()); w=near==1
        if w.sum()>20:
            z=q[w]; J=pairs(len(z)); z2=np.array([0,2,1,3])[z]; f=lambda z:float((z[J[0]]>z[J[1]])[z[J[0]]!=z[J[1]]].mean()); out["2637"],out["2367"]=f(z2),f(z)
        dd=np.abs(T[i,near])*2**D; out["share"]=len(T)/N; out["off"]=(float(np.median(dd)),float(np.quantile(dd,.9)))
    u=U*2**D; f=u-np.floor(u); out["wall"]=float(((f<.1)|(f>.9)).any(1).mean()); c,cn=np.unique(np.floor(u).astype(int),axis=0,return_counts=True); out["cells"],out["percell"]=len(c),N/len(c); return out
def show(name,o):
    t=o["tail"]; s="%-34s %8d  box %.4f (grid level %.4f) | "%(name,o["n"],o["box"],o["boxD"])
    s+="tail %.2f%% [%s] table %.3f, 2637 %.3f v 2367 %.3f, off cut %.2f/%.2f cells"%(100*o["share"],t[1][:26],o["table"],o.get("2637",np.nan),o.get("2367",np.nan),*o["off"]) if t else "no tail"
    p1=o["box"]<.05; p2=bool(t) and o["table"]<.1 and o.get("2637",9)<o.get("2367",9); print(s+" | near cell walls %.2f, %d cells, %.1f a cell | box %s tail %s"%(o["wall"],o["cells"],o["percell"],"PASS" if p1 else "fail","PASS" if p2 else "fail"),flush=True); return p1 and p2
if __name__=="__main__":
    print("THE VIDEOS"); 
    for n,D,sh in (("locus-piece",5,-.58/158.1),("dual",7,0),("dual",8,0),("fend-rest",7,0),("fend-rest",8,0)):
        c,s=CUBE[n]; U=orient((load(n)@frame(n).T-(np.array(c)-s/2))/s,*WAY[n]); show("%s, depth %d"%(n,D),score(U,D,sh))
    won={}
    for sn,f in R.SHAPES.items():
        bx=R.bounds(f)
        for D in (5,6,7):
            for mode in ("blocks","smooth","sharp"):
                V,F,E=R.remesh(f,D,mode,box=bx); print("\n%s, depth %d, %s: %d corners, %d faces"%(sn.upper(),D,mode,len(V),len(F)))
                L={"A corners (OBJ, X3D)":V,"B PLY smooth":R.ply_smooth(V,F),"C PLY flat":R.ply_flat(V,F),"D face centres":V[F].mean(1),"E STL":R.stl(V,F),**{"F subdivided %d"%l:R.subsurf(V,F,l) for l in ((1,2,3) if D<7 else (1,))},**{"H subdivided %d, face centres"%l:R.subfaces(V,F,l)[0] for l in ((1,2,3) if D<7 else (1,))},**{"H subdivided %d, PLY"%l:R.subfaces(V,F,l)[1] for l in ((1,2,3) if D<7 else (1,))},"G random on faces":R.onfaces(V,F,512*512)}
                for k,U in L.items():
                    if show(k,score(U,D)): won.setdefault((k,mode,D),[]).append(sn)
    print("\nPASSES BOTH in:"); [print("  ",k,v) for k,v in won.items()]
