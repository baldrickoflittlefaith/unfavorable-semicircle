"Shared: the stripe places and their labels, DUAL's numbers, the two ways of splitting the rows."
import numpy as np, sys
Z=np.load(sys.argv[1]); G=Z["GOLDEN-2022"].astype(int); D=Z["DUAL"].astype(float)
NAMES=["black","dark red","olive","red","orange"]; COL=np.array([(0,0,0),(128,0,0),(95,96,32),(255,1,1),(192,127,64)])
Y=np.arange(173,376,2); XS=np.arange(387,769,2); q=G[Y][:,XS]
lab=np.full(q.shape[:2],-1)
for i,c in enumerate(COL): lab[(np.abs(q-c).max(2)<=1)]=i
lit=(lab>0).mean(1)>.4
def feats(a):
    r,g,b=a[...,0],a[...,1],a[...,2]; mx=a.max(-1); mn=a.min(-1); c=mx-mn+1e-9; l=(mx+mn)/2; s=c/(255-np.abs(2*l-255)+1e-9)*255
    h=np.where(mx==r,((g-b)/c)%6,np.where(mx==g,(b-r)/c+2,(r-g)/c+4))*42.5
    return np.stack([r,g,b,h,s,l,mx,mn,.299*r+.587*g+.114*b],-1)
FN=["red","green","blue","hue","sat","light","max","min","luma"]
alt=np.arange(len(Y))%2==0; blk=(np.arange(len(Y))//8)%2==0; SPL={"alternate":alt,"blocks of 8":blk}
def smooth(a,sd):
    from scipy.ndimage import gaussian_filter1d; return gaussian_filter1d(a,sd,axis=1)
