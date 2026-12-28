"""Question 2: every real output against the marks, with analysis/blender-remesh/score.py as it stands. Usage: score_real.py WORKDIR"""
import sys; sys.path[:0]=["analysis/blender-remesh","analysis/point-order"]
import warnings; warnings.filterwarnings("ignore")
from score import *
W=sys.argv[1]      # after the imports: orders.py has a W of its own
won={}
def old_ply(V,F):
    """v2.79 export_ply.py, flat faces: a corner is written once for every different face direction round it, at its first use"""
    N=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]); N=np.round(N/(np.linalg.norm(N,axis=1)[:,None]+1e-30),6)+0.; u,k=np.unique(N,axis=0,return_inverse=True); q=F.ravel().astype(np.int64)*len(u)+np.repeat(k.ravel(),4); i=np.sort(np.unique(q,return_index=True)[1]); return V[F.ravel()[i]]
def outputs(Z):
    V,F=Z["V"],Z["F"]; o={k[2:]:Z[k] for k in Z.files if k.startswith("o:")}; o["2016 OBJ rule"]=V; o["2016 PLY rule, flat"]=old_ply(V,F); o["2016 PLY rule, smooth"]=V[F.ravel()[np.sort(np.unique(F.ravel(),return_index=True)[1])]]; o["2016 STL rule"]=V[F[:,[0,1,2,2,3,0]]].reshape(-1,3); return o
if __name__=="__main__":
    for si,sn in enumerate(R.SHAPES):
        for D in (5,6,7):
            for mode in ("BLOCKS","SMOOTH","SHARP"):
                Z=np.load("%s/s%d_d%d_%s.npz"%(W,si,D,mode)); print("\n%s, depth %d, %s"%(sn.upper(),D,mode))
                for k,P in outputs(Z).items():
                    if len(P)<200: print("%-34s %d points: nothing to score"%(k,len(P))); won.setdefault((k,D,mode),[]).append((np.nan,0,False,False)); continue
                    s=score((P-Z["org"])/float(Z["side"]),D); show(k,s); t=s["tail"]; won.setdefault((k,D,mode),[]).append((s["box"],s["share"] if t else 0,s["box"]<.05,bool(t) and s["table"]<.1 and s.get("2637",9)<s.get("2367",9)))
    print("\nSUMMARY: wrong pairs and tail, worst and best of the nine runs at each depth (3 shapes x 3 modes); shapes that pass both, for Blocks / Smooth / Sharp")
    for k in dict.fromkeys(k for k,_,_ in won):
        print("%-38s"%k,end="")
        for D in (5,6,7): r=[won[k,D,m] for m in ("BLOCKS","SMOOTH","SHARP")]; a=[x for q in r for x in q]; print(" | depth %d: wrong %.3f-%.3f, tail %.1f-%.1f%%, tail right %d of 9, both %s"%(D,np.nanmin([x[0] for x in a]),np.nanmax([x[0] for x in a]),100*min(x[1] for x in a),100*max(x[1] for x in a),sum(x[3] for x in a),"/".join(str(sum(x[2] and x[3] for x in q)) for q in r)),end="")
        print()
