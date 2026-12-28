"""How long is each colour held? All eight copies carried onto the first and averaged, frame by frame (videos 0, 2, ... 14)."""
import numpy as np
rd=lambda k:np.fromfile("viewer/composites/series/locus-%d.rgb"%k,np.uint8).reshape(-1,3).astype(float)
P=np.load("analysis/locus-grid/work/piece.npy"); G=np.load("analysis/locus-grid/work/G.npy"); H=len(P)//2
R=[rd(2*k) for k in range(8)]; n=786151; W=[]
for k,a in enumerate(R):
    a=a[:n].copy(); a[a.max(1)<60]=np.nan
    b=np.full((H,3),np.nan); z=a[1:1+6*(H-1)].reshape(-1,6,3); b[:H-1]=np.nanmean(z,1); ok=~np.isnan(b[:,0])&~np.isnan(P[:H,0]); M=np.linalg.lstsq(np.c_[b[ok],np.ones(ok.sum())],P[:H][ok],rcond=None)[0]; W.append(np.c_[a,np.ones(n)]@M)
W=np.stack(W); m=np.nanmean(W,0);
print("frame-level spread",np.nanstd(W,0).mean(0).round(2))
i0=30001
D=G/np.linalg.norm(G,axis=1)[:,None]
for j in range(i0,i0+72): print(j%6,(m[j]@D.T).round(1), "*" if j%6==1 else "")
d=np.linalg.norm(np.diff(m,axis=0),axis=1); print([round(float(np.nanmean(d[i::6])),2) for i in range(6)]); print("strength per point by frame of the six:",[[round(float(abs(np.nanmean(np.exp(2j*np.pi*(m[i::6]@g))))),3) for g in G] for i in range(6)])
