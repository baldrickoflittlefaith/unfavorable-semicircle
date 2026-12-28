"""Fourth addition: is LOCUS's repeat at 128 boxes to a side real? Exploring only."""
import sys; sys.path[:0]=["analysis/blender-remesh","analysis/point-order"]
from score import *
c,s=CUBE["locus-piece"]; n=np.arange(40,260.1,.25); P0=load("locus-piece"); M=frame("locus-piece")
def st(x): return np.array([abs(np.exp(2j*np.pi*k*x/s).mean()) for k in n])
def tops(v,m=5):
    o=[]; w=v.copy()
    for _ in range(m): i=w.argmax(); o.append("%.2f:%.3f"%(n[i],v[i])); w[abs(n-n[i])<3]=0
    return " ".join(o)
Q=P0@M.T
for a in range(3): v=st(Q[:,a]); print("piece, grid direction",a,"strongest repeats (boxes to a side : strength)",tops(v),"| at 128 %.3f, middle of all %.4f"%(v[n==128][0],np.median(v)),flush=True)
r=np.random.default_rng(0); D=r.normal(size=(200,3)); D/=np.linalg.norm(D,axis=1)[:,None]; m=(n>120)&(n<136); k=n[m][::4]; T=P0[::4]; b=np.array([max(abs(np.exp(2j*np.pi*q*(T@d)/s).mean()) for q in k) for d in D]); print("200 other directions, best between 120 and 136: middle %.4f, 95 percent %.4f, most %.4f; direction of the most, along the grid directions: %s"%(np.median(b),np.quantile(b,.95),b.max(),abs(M@D[b.argmax()]).round(2)),flush=True)
for a in range(3): print("red green blue"[4*a if a<2 else 10:][:5].strip(),"alone:",tops(st(P0[:,a])))
for j in range(8):
    X=load("locus-copy-%d"%j)@M.T; print("copy",j,"| ".join(" dir %d %s"%(a,tops(st(X[:,a]),2)) for a in range(3)),flush=True)
