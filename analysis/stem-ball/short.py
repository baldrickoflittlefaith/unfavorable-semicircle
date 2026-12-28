"""How far the video falls short after a jump, by size of the jump and corner, on the seven discs.   nice PYTHON -B analysis/stem-ball/short.py > analysis/stem-ball/short.txt"""
import sys; sys.path[:0]=["analysis/stem-ball","analysis/stem-blender"]; from joins import *; from shapes import *; from data import turn
np.set_printoptions(linewidth=230,precision=2,suppress=True); from data import rounds; np.seterr(all="ignore"); A=rounds()[:3]
Q=subdivide(*PLANE,5); rows=[]
S={"first":7,"A":11225,"B":13401,"D":17023,"E":19199,"tiny":21375,"F":23551}
for nm,a in S.items():
  for side in (0,1):
    X=view(A,a+1024*side,1024); P=X.mean(0)
    from itertools import permutations
    best=None
    for r in range(4):
        for rev in (0,1):
            o=[(r+(-1)**rev*j)%4 for j in range(4)]; q=Q[:,o]; f,d=turn(P.reshape(-1,3),q.reshape(-1,3)); M=f(q.reshape(-1,3)).reshape(-1,4,3); e=((M-P)**2).sum()
            if best is None or e<best[0]: best=(e,M,o)
    M=best[1]; R=P-M; k=np.arange(1,1024)
    J=M[k,0]-M[k-1,3]; j=np.linalg.norm(J,axis=1); u=J/j[:,None]
    for t in range(4): 
        J1=M[k,t]-M[k-1,3]; j1=np.linalg.norm(J1,axis=1); rows+= [(nm,side,t,a_,b_) for a_,b_ in zip(j1,-(R[k,t]*J1/j1[:,None]).sum(1))]
    rows+=[(nm,side,4,a_,b_) for a_,b_ in zip(j[:-1],-(R[k[1:],0]*u[:-1]).sum(1))]
r=np.array([(x[2],x[3],x[4]) for x in rows]); ed=[0,.2,.4,.7,1,1.5,2,3,4,6,9,14,30]
for t in range(5): print("corner",t+1 if t<4 else "next face, corner 1","shortfall by jump",[(ed[i+1],int(((r[:,0]==t)&(r[:,1]>ed[i])&(r[:,1]<=ed[i+1])).sum()),round(float(r[(r[:,0]==t)&(r[:,1]>ed[i])&(r[:,1]<=ed[i+1]),2].mean()),2)) for i in range(12) if ((r[:,0]==t)&(r[:,1]>ed[i])&(r[:,1]<=ed[i+1])).any()])
