"""Third addition: do LOCUS's points lie on the flat sides of blocks? Usage: middle.py WORKDIR"""
import sys,glob; sys.path[:0]=["analysis/blender-remesh","analysis/point-order"]
from score import *
W=sys.argv[1]; c,s=CUBE["locus-piece"]
def mid(U,name):
    f=U*32%1; best=np.array([np.angle(np.exp(2j*np.pi*f[:,a]).mean())/(2*np.pi) for a in range(3)]); H=[np.histogram((f[:,a]-best[a]+.05)%1,20,(0,1))[0] for a in range(3)]
    d=np.abs((f-best+.5)%1-.5); n=(d<.1).sum(1); u,k=np.unique(morton(U,5),return_counts=True)
    print("%-78s near the middle in 0,1,2,3 directions: %s | points a box %.0f | middle at %s"%(name," ".join("%.3f"%(n==i).mean() for i in range(4)),len(U)/len(u),(best%1).round(2)),flush=True)
mid(orient((load("locus-piece")@frame("locus-piece").T-(np.array(c)-s/2))/s,*WAY["locus-piece"])-.58/s,"LOCUS")
for si,sn in enumerate((*R.SHAPES,"coral")):
    for p in ("depth 5 BLOCKS, depth 7 SMOOTH","depth 5 BLOCKS, depth 7 BLOCKS","depth 7 SMOOTH"):
        Z=np.load("%s/L%d_%s.npz"%(W,si,p))
        for o in ("face centres","points on faces"):
            for b in (.3,.6,.85): U=(Z["o:"+o]-Z["org"])/float(Z["side"]); mid((U+np.random.default_rng(1).normal(0,b/s,U.shape)).clip(0,1-1e-9),"%s, %s, %s, blur %.2f"%(sn,p,o,b))
