import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
for nm,Z in (("YUV",unwaved(np.load(o+"/yuv.npy"))),("RGB",unwaved(np.load(o+"/rgb.npy")))):
    lab=np.load(o+"/lab.npy"); X=rounds(Z); n=np.bincount(lab,minlength=P); ok=n[lab]>=4
    r=np.zeros_like(X)
    for k in range(6):
        s=np.stack([np.bincount(lab,X[k][:,c],P) for c in range(3)],1); r[k]=X[k]-(s[lab]-X[k])/np.maximum(n[lab]-1,1)[:,None]
    R=r.reshape(-1,3); K=np.tile(ok,6); t=np.where(K)[0]; t=t[(t>6)&(t<6*P-6)]
    print(nm,"residual sd",R[t].std(0).round(2)); 
    M=Z[:6*P]-Z[:6*P].mean(0); tr=M-R   # estimate of the true colour from the others
    for lag in (-4,-3,-2,-1,1,2,3,4):
        d=Z[:6*P][t+lag]-tr[t]-Z[:6*P].mean(0); print("  toward frame",lag,"slope per channel",[round(float((R[t,c]*d[:,c]).sum()/(d[:,c]**2).sum()),4) for c in range(3)],"corr",[round(float(np.corrcoef(R[t,c],d[:,c])[0,1]),3) for c in range(3)])
    print("  toward the mean colour: slope",[round(float((R[t,c]*-tr[t,c]).sum()/(tr[t,c]**2).sum()),4) for c in range(3)])
    print("  residual size by distance from the middle colour (quintiles)"); m=np.linalg.norm(tr[t],axis=1); e=np.linalg.norm(R[t],axis=1); q=np.quantile(m,np.linspace(0,1,6)); print("   ",[(int(q[i]),round(float(np.median(e[(m>=q[i])&(m<=q[i+1])])),1)) for i in range(5)])
    print("  residual correlation with the next frame's residual",np.round([np.corrcoef(R[t[:-1]][np.diff(t)==1][:,c],R[t[1:]][np.diff(t)==1][:,c])[0,1] for c in range(3)],3))
    # by neighbours' key-frame or place in time
