import sys; sys.path.insert(0,"analysis/point-order")
from cube import *
U=np.load("analysis/locus-grid/work/U.npy"); P=np.load("analysis/locus-grid/work/piece.npy"); g=~np.isnan(P[:,0])&~np.isnan(U[:,0]); U,P=U[g],P[g]; Q=P@frame("locus-piece").T
M=np.linalg.lstsq(np.c_[Q,np.ones(len(Q))],U,rcond=None)[0]; print("a. grid cells across the cube, and its centre in cells (clumps at whole numbers, gaps at .5)")
for s in (157.37,158.11,158.37): print("   side",s,"=",(s*np.linalg.norm(M[:3],axis=0)).round(2),"cells")
C=np.array([[-97.73,120.25,-103.41],[-97.8,120.34,-103.31],[-97.64,120.39,-103.3],[-97.66,120.38,-103.34],[-97.65,120.42,-103.41],[-97.72,120.42,-103.3]]); print((np.c_[C,np.ones(6)]@M).round(2).tolist())
print("   where points sit between whole numbers (tenths, -.5 to .5):",[np.histogram((U[:,a]+.5)%1-.5,10,(-.5,.5))[0].tolist() for a in range(3)])
print("b. first cut of each shape: points on the wrong side, and how far from the cut")
for n,c,a,d,s in (("dual",(124.05,127.8,60.82),0,1,251.3),("locus-piece",(-97.69,120.39,-103.33),0,1,158.1),("fend-rest",(127.69,127.44,98.19),0,1,284.)):
    Q=load(n)@frame(n).T; x=Q[:,a]-c[a]; k=np.arange(len(x)); t=(x<0).sum(); w=(x>0)!=(k>=t); d=np.abs(x[w]); print("  ",n,"wrong %.4f"%w.mean(),"distance in levels: half within %.1f, nine tenths within %.1f"%tuple(np.quantile(d,[.5,.9])),"| all points within 2 levels of the cut: %.4f"%(np.abs(x)<2).mean())
print("c. copies of itself: share of the spread of run k explained by run 0, best straight-line fit")
P=np.load("analysis/locus-grid/work/piece.npy"); H=131025; F=np.full((2**18,3),np.nan); F[:H]=P[:H]; F[2**17:2**17+H]=P[H:2*H]; S={"locus-piece":F}
for n in ("dual","fend-rest"): S[n]=load(n)
for n,F in S.items():
    m=len(F)//8; r=[]
    for k in range(1,8):
        A,B=F[:m],F[k*m:(k+1)*m]; g=~np.isnan(A[:,0])&~np.isnan(B[:,0]); X=np.c_[A[g],np.ones(g.sum())]; e=B[g]-X@np.linalg.lstsq(X,B[g],rcond=None)[0]; r.append(round(float(1-e.var(0).sum()/B[g].var(0).sum()),3))
    print("  ",n,r)
