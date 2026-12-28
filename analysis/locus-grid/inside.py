"""Inside the full cells: how many points, are they arranged alike from cell to cell, and is the quarter-cell step seen in single copies?"""
import sys; sys.path.insert(0,"analysis/locus-grid")
from grid import *
U=np.load("analysis/locus-grid/work/U.npy"); U=U[~np.isnan(U[:,0])]; q=np.round(U).astype(int); C=np.load("analysis/locus-grid/work/cells.npy"); lo=q.min(0)-1
F=C>=10; full=F.copy()
for a in range(3):
    for s in(1,-1): full&=np.roll(F,s,a)
c=C[full]; print("cells with all six neighbours filled",len(c),"points each: mean %.1f sd %.1f (pure chance sd %.1f)"%(c.mean(),c.std(),c.mean()**.5),"5-95%",np.percentile(c,[5,25,50,75,95]))
ix=np.full(C.shape,-1); ix[full]=np.arange(full.sum()); id=ix[tuple((q-lo).T)]; s=np.floor((U-q+.5)*4+.5).astype(int)%4; k=s[:,0]*16+s[:,1]*4+s[:,2]; m=id>=0
T=np.zeros((full.sum(),64)); np.add.at(T,(id[m],k[m]),1); p=T.mean(0); print("average points per quarter-cell in them (2 = the thickest place, the middle of the cell; 0 = the edge):"); print(p.reshape(4,4,4).round(2))
r=np.random.default_rng(0); L=T.sum(1,keepdims=True); ex=L*p/p.sum(); v=((T-ex)**2).sum()/ex.sum(); print("scatter round that average pattern, 1 = pure chance: %.2f"%v)
G=np.load("analysis/locus-grid/work/G.npy"); rd=lambda p:np.fromfile("viewer/composites/"+p+".rgb",np.uint8).reshape(-1,3).astype(float)
def uq(fs): p=np.unique(np.concatenate([rd(f) for f in fs]),axis=0); return p[p.max(1)>60]
print("strength (random = about 1) at the 4.96 repeat and at a quarter of it, three directions")
for n,fs in [("locus copy %d"%k,["series/locus-%d"%(2*k),"series/locus-%d"%(2*k+1)]) for k in range(8)]+[("dual",["series/dual-%d"%i for i in range(10)]),("fend",["series/fend-%d"%i for i in range(20)]),("golden",["one-offs/golden"])]:
    P=uq(fs); print("  ",n,len(P),[round(float(refine(P,g)[1]),1) for g in G],[round(float(refine(P,4*g)[1]),1) for g in G])
