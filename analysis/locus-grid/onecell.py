"""All cells laid on top of each other: where in a cell are the points? Top rows: slabs through the cell. Bottom: the points added along each axis."""
import numpy as np
from PIL import Image,ImageDraw
U=np.load("analysis/locus-grid/work/U.npy"); U=U[~np.isnan(U[:,0])]; F=(U+.5)%1     # the thickest place is at 0.5 here
n=40; H,_=np.histogramdd(F,bins=n,range=[(0,1)]*3); H/=H.mean(); S=300
def up(a,m): return np.asarray(Image.fromarray((np.clip(np.tile(a,(2,2))/m,0,1)*255).astype(np.uint8)).resize((S,S),Image.BICUBIC))
rows=[]
for ax in range(3):
    T=np.moveaxis(H,ax,0); rows.append(np.concatenate([up(T[np.arange(j*5-2,j*5+3)%n].mean(0),6) for j in range(8)],1))
im=np.concatenate(rows+[np.concatenate([up(H.mean(a),3) for a in range(3)]+[np.zeros((S,S*5),np.uint8)],1)]); im=Image.fromarray(im); d=ImageDraw.Draw(im)
for i in range(3):
    for j in range(8): d.text((j*S+4,i*S+4),"axis %d at %.3f"%(i,(j*5/40+.5)%1),fill=255)
im.save("analysis/locus-grid/one-cell.png")
i=np.argsort(-H.ravel())[:40]
for k in i: x=np.unravel_index(k,H.shape); print(((np.array(x)+.5)/n+.5)%1, round(H.ravel()[k],1))
