"""Question 3: marks L1 to L5 for LOCUS and for every real output, in LOCUS's cube. Usage: locus_like.py WORKDIR"""
import sys; sys.path[:0]=["analysis/blender-remesh","analysis/point-order"]
import warnings,contextlib,io,glob; warnings.filterwarnings("ignore")
from score import *; from faces import listing
with contextlib.redirect_stdout(io.StringIO()): from walls import wall
W=sys.argv[1]      # after the imports: orders.py has a W of its own
c,s=CUBE["locus-piece"]; tot={}
def marks(U,name,key=None,D=5):
    N=len(U); g=np.linspace(0,N-1,min(N,100000)).astype(int); I=pairs(len(g)); V=U[g]; t=tail(U); m=dict(box=bad(morton(V,5),I),walls=bad(wall(V*32,5,.6/(s/32)),I),table=bad(listing(V*128,7),I),tail=(N-t[0])/N if t else 0); f=U*32%1; m["near"]=float(((f<.1)|(f>.9)).any(1).mean())
    m["rep"]=[float(abs(np.exp(2j*np.pi*32*U[:,a]).mean())) for a in range(3)]; m["r128"]=[float(abs(np.exp(2j*np.pi*128*U[:,a]).mean())) for a in range(3)]; q=np.unique(morton(U,5),return_counts=True)[1]
    L=[.03<=m["box"]<=.05,m["walls"]<.014 and m["walls"]<m["table"],.02<=m["tail"]<=.045,.35<=m["near"]<=.45,min(m["rep"])>=.1]
    print("%-92s %7d pts | plain %.4f, walls %.4f, faces at 7 %.4f | tail %.1f%% | near walls %.2f | repeat at 32: %s, at 128: %s | boxes %d, %.0f a box, those with 6 full neighbours not counted apart | L1-L5 %s = %d"%(name,N,m["box"],m["walls"],m["table"],100*m["tail"],m["near"],"/".join("%.2f"%x for x in m["rep"]),"/".join("%.2f"%x for x in m["r128"]),len(q),N/len(q),"".join(".Y"[int(x)] for x in L),sum(L)),flush=True)
    if key: tot.setdefault(key,[]).append(L)
    return m
if __name__=="__main__":
    X=orient((load("locus-piece")@frame("locus-piece").T-(np.array(c)-s/2))/s,*WAY["locus-piece"])-.58/s; marks(X,"LOCUS")
    for si,sn in enumerate((*R.SHAPES,"coral")):
        print("\n"+sn.upper())
        for p in sorted(glob.glob("%s/L%d_*.npz"%(W,si))):
            Z=np.load(p); nm=p.split("/L%d_"%si)[1][:-4]; O=[k for k in Z.files if k.startswith("o:")]
            if not O: print(nm,": nothing came out"); continue
            for k in O:
                U=(Z[k]-Z["org"])/float(Z["side"])
                for bl in (0,.3): marks(np.clip(U+np.random.default_rng(1).normal(0,bl/s,U.shape),0,1-1e-9) if bl else U,"%s, %s, blur %.1f"%(nm,k[2:],bl),("%s, %s"%(nm,k[2:]),bl) if si<3 else None)
    print("\nSUMMARY: in how many of the three shapes each mark is met, L1 L2 L3 L4 L5; most first (blur 0.3)")
    r=[(sum(all(x[i] for x in v) for i in range(5)),sum(map(sum,v)),k[0],[sum(x[i] for x in v) for i in range(5)]) for k,v in tot.items() if k[1]==.3]
    for a,b,k,v in sorted(r,reverse=True): print("  %-75s %s  marks met in all three: %d"%(k,v,a))
