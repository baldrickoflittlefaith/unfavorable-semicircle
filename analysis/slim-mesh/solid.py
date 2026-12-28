"""Which points of the grid are inside the surface; writes the corners, squares and inside points as CSV.  PYTHON -B analysis/slim-mesh/solid.py SCRATCH"""
import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
import numpy as np,os
from surface import quad,inv
place=np.load(o+"/place2.npy"); off=16; S=np.zeros((3,33,33,33),bool)
for d in range(3):
    X=np.zeros((33,33,33),bool)
    for r,s in place:
        if inv[r,3]!=d: continue
        p=inv[r,:3].copy()+1; p[d]-=1; p-=off; q=p.copy(); q[d]+=1; X[tuple(q)]^=True      # the grid edge from p to q crosses the surface
    S[d]=np.logical_xor.accumulate(X,axis=d)
print("inside points found along x, y, z:",S.sum((1,2,3)).tolist(),"equal:",bool((S[0]==S[1]).all() and (S[0]==S[2]).all())); I=np.argwhere(S[0]); from scipy.ndimage import label; print("solid pieces (six neighbours):",label(S[0])[1],"with 26:",label(S[0],np.ones((3,3,3)))[1],"holes inside:",label(~S[0])[1]-1)
def new(f): assert not os.path.exists(f),f; return f
np.savetxt(new("analysis/slim-mesh/inside.csv"),I,fmt="%d",delimiter=",",header="x,y,z",comments="")
Q=[[tuple((np.array(c)-off).tolist()) for c in quad(r,s)] for r,s in place]; V=sorted({c for q in Q for c in q}); key=lambda c:sum(((c[0]>>b&1)*4+(c[1]>>b&1)*2+(c[2]>>b&1))<<(3*b) for b in range(6)); V.sort(key=key); num={c:i for i,c in enumerate(V)}
np.savetxt(new("analysis/slim-mesh/corners.csv"),np.c_[np.arange(len(V)),V],fmt="%d",delimiter=",",header="corner,x,y,z",comments=""); np.savetxt(new("analysis/slim-mesh/squares.csv"),[[n]+[num[c] for c in q] for n,q in enumerate(Q)],fmt="%d",delimiter=",",header="square,sent_first,sent_second,not_sent,sent_third",comments=""); print(len(V),"corners",len(Q),"squares")
