"""The seven large faces against the discs.   nice PYTHON -B analysis/stem-ball/seven.py > analysis/stem-ball/seven.txt"""
import sys; sys.path[:0]=["analysis/stem-ball","analysis/stem-blender"]; from joins import *; from shapes import *; from data import *; import itertools
np.set_printoptions(linewidth=200,precision=2,suppress=True); c=corners(groups()); L=c[:7]; A=rounds()[:3]; Q=subdivide(*PLANE,5)
S={"first":7,"A":11225,"B":13401,"C":15577,"D":17023,"E":19199,"tiny":21375,"F":23551}
def norm(p): u=np.linalg.svd(p-p.mean(0))[2]; return u[2]
D={}
for k,a in S.items():
    n=1024 if k!="C" else 1446; P=A[:,a:a+n].mean((0,2)); N=norm(P); o={}
    if k!="C": f,d=turn(P,Q.mean(1)); sq=f(PLANE[0][[0,1,3,2]]); s=sq[1]-sq[0]; D[k]=(P.mean(0),N,s/np.linalg.norm(s),np.linalg.norm(s))
    else: D[k]=(P.mean(0),N,None,None)
for i,q in enumerate(L):
    n=norm(q); s=q[1]-q[0]; e=np.linalg.norm(s); u=s/e; r=[]
    for k,(m,N,sd,l) in D.items():
        a=np.degrees(np.arccos(min(1,abs(n@N)))); g=abs((m-q.mean(0))@n); r.append(f"{k}: normal {a:.0f} mid {np.linalg.norm(m-q.mean(0)):.1f} plane {g:.1f}"+(f" size {e/l:.2f}" if l else ""))
    print(i+1,"middle",q.mean(0).round(1),"side",round(float(e),1)," | ".join(r))
g=np.linalg.norm(L.reshape(-1,3)[:,None]-L.reshape(-1,3)[None],axis=2); print("corners of different faces nearer than 4 levels:",[(i//4+1,i%4+1,j//4+1,j%4+1,round(float(g[i,j]),1)) for i in range(28) for j in range(i) if i//4!=j//4 and g[i,j]<4])
no=np.array([norm(q) for q in L]); N=np.array([D[k][1] for k in "ABCDEF"]+[D["first"][1],D["tiny"][1]]); an=np.degrees(np.arccos(np.clip(abs(no@N.T),0,1))); from scipy.optimize import linear_sum_assignment as H; i,j=H(an); print("best one-to-one of normals: mean angle",an[i,j].mean().round(1)); rng=np.random.default_rng(1); v=[]
for _ in range(2000): x=rng.normal(size=(7,3)); x/=np.linalg.norm(x,axis=1)[:,None]; a=np.degrees(np.arccos(np.clip(abs(x@N.T),0,1))); i,j=H(a); v.append(a[i,j].mean())
print("random faces: mean",np.mean(v).round(1),"5%",np.percentile(v,5).round(1),"share as good",np.mean(np.array(v)<=an[H(an)].mean()))
print("angles in order (list order):",[round(float(an[k,l]),0) for k,l in zip(range(7),(6,0,1,2,3,4,7))])
