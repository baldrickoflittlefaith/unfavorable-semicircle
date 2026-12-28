"""The sharpest piece we can make: the first two frames of each held colour, all eight copies carried onto copy 0 and averaged. Writes work/piece.npy"""
import numpy as np, warnings; warnings.simplefilter("ignore")
rd=lambda k:np.fromfile("viewer/composites/series/locus-%d.rgb"%k,np.uint8).reshape(-1,3).astype(float)
def v(k):
    a=rd(k); a[a.max(1)<60]=np.nan; a=np.concatenate([a,np.full((7,3),np.nan)])[1:1+6*131025].reshape(-1,6,3); m=np.nanmean(a[:,:2],1); return np.where(np.isnan(m),np.nanmean(a,1),m)
C=[np.concatenate([v(2*k),v(2*k+1)]) for k in range(8)]; A=C[0]
for it in range(3):
    W=[]
    for B in C:
        X=np.c_[B,np.ones(len(B))]; X=np.c_[X,X[:,:3]**2/256] if it else X; ok=~np.isnan(X[:,0])&~np.isnan(A[:,0]); W.append(X@np.linalg.lstsq(X[ok],A[ok],rcond=None)[0])
    W=np.stack(W); A=np.nanmean(W,0)
print("points",(~np.isnan(A[:,0])).sum(),"spread of the copies",np.nanstd(W,0).mean(0).round(2)); np.save("analysis/locus-grid/work/piece.npy",A)
