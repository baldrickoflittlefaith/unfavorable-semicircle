"""Half A only: what sets pixels that are mixed apart from those that differ from the copy but are not mixed?   -> whyA.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from lib import *
O,p=orbits(lay(rgb())); h=halves(len(O)); O=O[h]; p=p[h]; S=step(O); n=147; yy,xx=np.mgrid[:n,:n]
a=np.concatenate([np.roll(S,-j,1) for j in range(4)]); pos=np.concatenate([np.stack([np.rot90(yy,j)[p[:,0]+73,p[:,1]+73],np.rot90(xx,j)[p[:,0]+73,p[:,1]+73]],1) for j in range(4)])
X,C=a[:,0],a[:,1]; diff=((X==0)&(C>=4))|((X==5)&(C<=1)); mid=((X==1)&(C>=4))|((X==4)&(C<=1)); d=(diff|mid).any(1); m=mid.sum(1)>=(diff|mid).sum(1)/2
r,c=pos.T
out=(r<16)|(r>93)|(c<16)|(c>133)
for nm,sel in (("all",d),("outside the block",d&out)):
    print(nm,sel.sum(),"mixed %.2f"%m[sel].mean())
    for k in (2,3,4,5): print("  row mod",k,[round(m[sel&(r%k==i)].mean(),2) for i in range(k)],"column mod",k,[round(m[sel&(c%k==i)].mean(),2) for i in range(k)])
    for t in (2,3): print("  turned by",t,"steps of green 0..5:",[(round(m[sel&(a[:,t,1]==i)].mean(),2),int((sel&(a[:,t,1]==i)).sum())) for i in range(6)])
    for t in (0,1,2,3):
        sat=np.ptp(np.array(LV)[a[:,t]],1)>60; print("  pixel at turn",t,"coloured: mixed %.2f, grey: %.2f"%(m[sel&sat].mean(),m[sel&~sat].mean()))
    print("  X dark, copy bright: %.2f; X bright, copy dark: %.2f"%(m[sel&(X[:,1]<=1)&(C[:,1]>=4)].mean(),m[sel&(X[:,1]>=4)&(C[:,1]<=1)].mean()))
g=np.zeros((21,21)); N=g.copy(); np.add.at(g,(r[d]//7,c[d]//7),m[d]); np.add.at(N,(r[d]//7,c[d]//7),1); np.set_printoptions(linewidth=200); print("per cent mixed, squares of 7"); print((100*g/np.maximum(N,1)).round().astype(int))
# rows and columns one by one
print("by row",[(i,int(100*m[d&(r==i)].mean())) for i in range(147) if (d&(r==i)).sum()>5]); print("by column",[(i,int(100*m[d&(c==i)].mean())) for i in range(147) if (d&(c==i)).sum()>5])
