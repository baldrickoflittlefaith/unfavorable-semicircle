"""The 32 faces of a unit's rim against the modifier's list, a ring and the editor's rule. After test.py.   nice PYTHON -B analysis/stem-ball/rim.py WORK > analysis/stem-ball/rim.txt"""
import sys; sys.path[:0]=["analysis/stem-ball","analysis/stem-blender"]; from joins import *; from data import turn
W=sys.argv[1]; X=np.load(W+"/ball8.npy"); M=X.mean((0,2)).reshape(8,416,3); G=np.load(W+"/model8.npy").mean(1).reshape(8,416,3)[:,384:]; D=M[:,384:]
from scipy.optimize import linear_sum_assignment as lsa
sets={"units 2 3 5":[1,2,4],"units 4 6 7":[3,5,6],"units 2 to 7":None}
def cost(U): return ((D[U].mean(0)[:,None]-G[U[0]][None])**2).sum(2)
for n,U in sets.items():
    C=cost(U) if U else (3*cost([1,2,4])+3*cost([3,5,6]))/6
    v=lambda o: float(np.sqrt(C[np.arange(32),o].mean())); g=G[(U or [1])[0]]; q=(g-g.mean(0))@np.linalg.svd(g-g.mean(0))[2].T; ring=np.argsort(np.arctan2(q[:,1],q[:,0]))
    print(n,"round the ring as numbers of the edge list:",ring.tolist()); print("   modifier",round(v(np.arange(32)),3),"free",round(v(lsa(C)[1]),3),"ring, best start",round(min(v(np.roll(ring[::z],k)) for z in (1,-1) for k in range(32)),3)," modifier's list started elsewhere, next best",round(min(v(np.roll(np.arange(32)[::z],k)) for z in (1,-1) for k in range(32) if (z,k)!=(1,0)),3))
    for p in (37,67,131,257): r=sorted((v(np.argsort((a+z*5*np.arange(32))%p)),a,z) for a in range(p) for z in (1,-1)); same=[x for x in r if x[0]<v(np.arange(32))+1e-9]; print("   editor's rule, table",p,"best",round(r[0][0],3),"starts that equal the modifier's list",sum(np.array_equal(np.argsort((a+z*5*np.arange(32))%p),np.arange(32)) for a in range(p) for z in (1,-1)),"of",2*p)
