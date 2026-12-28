"""First addition: is it the same small object in every box of LOCUS? Usage: cells.py WORKDIR"""
import sys; sys.path[:0]=["analysis/blender-remesh","analysis/point-order"]
from score import *
W=sys.argv[1]      # after the imports: orders.py has a W of its own
c,s=CUBE["locus-piece"]
def test(U,name):
    k=morton(U,5); g=np.argsort(k,kind="stable"); u,st,n=np.unique(k[g],return_index=True,return_counts=True); rk=np.arange(len(k))-np.repeat(st,n); nn=np.repeat(n,n); ok=nn>=30; f=(U[g]*32%1)[ok]; b=(rk[ok]*20//nn[ok]).astype(int)
    m=np.stack([np.bincount(b,f[:,a],20)/np.bincount(b,minlength=20) for a in range(3)],1); print("%-60s boxes %d, points %d | explained by the step: %.3f"%(name,(n>=30).sum(),ok.sum(),1-((f-m[b])**2).sum()/((f-f.mean(0))**2).sum()),flush=True)
X=orient((load("locus-piece")@frame("locus-piece").T-(np.array(c)-s/2))/s,*WAY["locus-piece"])-.58/s; test(X,"LOCUS")
for si,sn in enumerate(R.SHAPES):
    for p,o in (("depth 5 SMOOTH","small ball"),("depth 7 SMOOTH","points on faces")):
        Z=np.load("%s/L%d_%s.npz"%(W,si,p)); q=[q for q in Z.files if q.startswith("o:"+o)][0]; U=(Z[q]-Z["org"])/float(Z["side"]); test((U+np.random.default_rng(1).normal(0,.3/s,U.shape)).clip(0,1-1e-9),sn+", "+p+", "+o)
print("mended control: the same ball on the corners of Blocks, the middles of the boxes")
for si,sn in enumerate(R.SHAPES):
    Z=np.load("%s/L%d_depth 5 SMOOTH.npz"%(W,si)); q=[q for q in Z.files if q.startswith("o:small ball")][0]; n=int(q.split("(")[1].split()[0]); C=Z[q][:n]-Z["V"][0]; Y=np.load("%s/L%d_depth 5 BLOCKS.npz"%(W,si)); U=((Y["V"][:,None]+C[None]).reshape(-1,3)-Y["org"])/float(Y["side"]); test((U+np.random.default_rng(1).normal(0,.3/s,U.shape)).clip(0,1-1e-9),sn+", depth 5 BLOCKS, small ball")
