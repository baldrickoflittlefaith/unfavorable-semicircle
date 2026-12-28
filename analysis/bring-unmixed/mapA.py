"""Half A only: where do pixels that differ from the copy show a middle step, and where not?   -> mapA.txt, mapA.png"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from lib import *; from PIL import Image
O,p=orbits(lay(rgb())); h=halves(len(O)); O=O[h]; p=p[h]; S=step(O)
X=np.concatenate([np.roll(S,-j,1)[:,0] for j in range(4)]); C=np.concatenate([np.roll(S,-j,1)[:,1] for j in range(4)])
# positions: row k of an orbit is rot90^k: the pixel of the original found by turning the coordinates
n=147; yy,xx=np.mgrid[:n,:n]; pos=[]
for j in range(4):
    r,c=np.rot90(yy,j),np.rot90(xx,j); pos.append(np.stack([r[p[:,0]+73,p[:,1]+73],c[p[:,0]+73,p[:,1]+73]],1))
pos=np.concatenate(pos)
diff=((X==0)&(C>=4))|((X==5)&(C<=1)); mid=((X==1)&(C>=4))|((X==4)&(C<=1)); print("per channel: differing and full",diff.sum(0),"differing and mixed",mid.sum(0))
print("channels mixed among differing, per pixel: rows number differing, columns number mixed"); H=np.zeros((4,4),int); np.add.at(H,((diff|mid).sum(1),mid.sum(1)),1); print(H)
im=np.full((n,n,3),60,np.uint8); d=(diff|mid).any(1); m=mid.sum(1)>=(diff|mid).sum(1)/2
im[pos[d&m][:,0],pos[d&m][:,1]]=(255,220,0); im[pos[d&~m][:,0],pos[d&~m][:,1]]=(0,90,255); Image.fromarray(im).resize((882,882),0).save("analysis/bring-unmixed/mapA.png")
g=np.zeros((7,7)); N=np.zeros((7,7)); np.add.at(g,(pos[d][:,0]//21,pos[d][:,1]//21),m[d]); np.add.at(N,(pos[d][:,0]//21,pos[d][:,1]//21),1); print("share mixed by place (21 x 21)"); print(np.round(g/N,2)); print(N.astype(int))
