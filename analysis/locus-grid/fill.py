"""Filled or empty? Points per cell, the size of the piece in cells, and how the cells touch. Cells are centred where the points are thickest."""
import numpy as np
U=np.load("analysis/locus-grid/work/U.npy"); U=U[~np.isnan(U[:,0])]; q=np.round(U).astype(int); lo=q.min(0); C=np.zeros(q.max(0)-lo+3,int); np.add.at(C,tuple((q-lo+1).T),1); np.save("analysis/locus-grid/work/cells.npy",C)
print("box of cells",(np.array(C.shape)-2).tolist(),"cells with any point",(C>0).sum(),"with 10+",(C>=10).sum())
e=[0,1,2,5,10,15,20,25,30,35,40,45,50,60,70,80,100,1000]; print("points per cell",[(a,int(((C>=a)&(C<b)).sum())) for a,b in zip(e,e[1:])])
from numpy.lib.stride_tricks import sliding_window_view as sw
N=sum(np.roll(C,s,a)>=10 for a in range(3) for s in(1,-1)); F=C>=10; print("filled cells by number of filled neighbours (0-6)",np.bincount(N[F],minlength=7),"mean points",[round(float(C[F&(N==i)].mean()),1) for i in range(7) if (F&(N==i)).any()])
print("empty cells wholly inside:",end=" ")
E=np.zeros_like(F); E[0]=1
while 1:
    X=E|np.roll(E,1,0)|np.roll(E,-1,0)|np.roll(E,1,1)|np.roll(E,-1,1)|np.roll(E,1,2)|np.roll(E,-1,2); X&=~F
    if (X==E).all(): break
    E=X
print((~E&~F).sum(),"empty cells reachable from outside, within the box",(E.sum()))
# where in a cell are points when the neighbour on that side is empty / filled?
f=(U-q)*4
for a in range(3):
    up=np.roll(F,-1,a)[tuple((q-lo+1).T)]; dn=np.roll(F,1,a)[tuple((q-lo+1).T)]
    for nm,s in (("both neighbours empty",~up&~dn),("both filled",up&dn),("only the lower filled",dn&~up)): print("axis",a,nm,s.sum(),"places -2..2 in half quarters",(np.histogram(f[s,a],8,(-2,2))[0]/max(s.sum(),1)).round(3))
