"""Undo the tilt: where in their cells do the points of the averaged piece sit? Positions are counted in cells from the point all copies turn about."""
import numpy as np
W="analysis/locus-grid/work/"; P=np.load(W+"piece.npy"); G=np.load(W+"G.npy"); c=np.load(W+"ctr.npy")
D=G/np.linalg.norm(G,axis=1)[:,None]; u,_,vt=np.linalg.svd(D); D=u@vt; s=np.linalg.norm(G,axis=1).mean(); print("cell %.3f levels; squared-up axes"%(1/s),D.round(4).tolist())
def ph(x): return np.angle(np.nanmean(np.exp(2j*np.pi*x),0))/2/np.pi
U=(P-c)@D.T; 
# one cell size for each axis: the strongest repeat close to 4.96
sz=[]
for a in range(3):
    t=np.linspace(4.9,5.03,261); z=[abs(np.nanmean(np.exp(2j*np.pi*U[:,a]/q))) for q in t]; sz.append(t[np.argmax(z)]); print("axis",a,"best cell",round(sz[-1],4),"amplitude",round(max(z),3))
U=U/np.array(sz); print("thickest places at (cells from the middle point)",ph(U).round(3)); 
U-=np.sign(np.nanmean(U,0))*0; f0=ph(U)
for a in range(3): U[:,a]*=np.sign(np.nanmedian(U[:,a]))
f0=ph(U); print("after pointing the axes into the piece",f0.round(3),"range",np.nanmin(U,0).round(2),np.nanmax(U,0).round(2),"0.1%-99.9%",np.nanpercentile(U,[.1,99.9],axis=0).round(2).tolist())
U=U-f0; np.save(W+"U.npy",U); ok=~np.isnan(U[:,0]); F=U[ok]%1
for a in range(3): print("axis",a,"share of points by place in the cell, tenths, the first centred where points are thickest:",(np.histogram((F[:,a]+.05)%1,10,(0,1))[0]/len(F)).round(3))
near=(np.abs((F+.5)%1-.5)<.1); print("points within 0.1 of the thickest place in 0,1,2,3 directions",(np.bincount(near.sum(1),minlength=4)/len(F)).round(3),"evenly spread would be [.512 .384 .096 .008]")
dw=np.sort(np.abs((F+.5)%1-.5),1); print("distance to the thickest place, tenths of 0.05",(np.histogram(dw[:,0],10,(0,.5))[0]/len(F)).round(3)); r=np.random.default_rng(0).random((200000,3)); r=np.sort(np.minimum(r,1-r),1); print("   evenly spread         ",(np.histogram(r[:,0],10,(0,.5))[0]/len(r)).round(3))
