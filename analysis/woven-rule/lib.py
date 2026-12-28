"Shared: the panels, the four classes, blocks. Run everything from the project folder."
import numpy as np, sys
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc
def pictures():
    G=np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB")).astype(np.float32)
    H=np.fromfile("viewer/composites/one-offs/harvest.rgb",np.uint8).reshape(700,750,3)[:,np.arange(750)%15!=8].astype(np.float32); return G,H
G,H=pictures()
BOX={"GOLDEN top left":(G,0,376,0,384),"GOLDEN bottom left":(G,386,674,0,384),"GOLDEN bottom right":(G,386,674,386,768),"HARVEST top left":(H,2,320,0,372)}
def get(k): a,y0,y1,x0,x1=BOX[k]; return a[y0:y1,x0:x1].copy()      # every corner is even, even: classes by local row and column
Z=np.load("analysis/shared-sources/set.npz")
def even(a): a=np.where(a<0,0,a).astype(np.float32); return a[:a.shape[0]//2*2,:a.shape[1]//2*2]
PLAIN={k:even(Z[k]) for k in ("HARVEST top right","HARVEST bottom","LOCK","RAPID")}
def cls(s): y,x=np.mgrid[:s[0],:s[1]]; return (y%2)*2+x%2             # 0 A, 1 B, 2 C, 3 D
def blocks(s,b=32): y,x=np.mgrid[:s[0],:s[1]]; return (y//b+x//b)%2, (y//b)*1000+x//b
def odd(r): return [(i,j) for i in range(-r,r+1) for j in range(-r,r+1) if (i+j)%2]
def feats(a,r):
    "colours at the odd template round every pixel; edges repeated by reflection, which keeps odd and even"
    p=np.pad(a,((r,r),(r,r),(0,0)),mode="reflect"); h,w=a.shape[:2]; return np.stack([p[r+i:r+i+h,r+j:r+j+w] for i,j in odd(r)],2)
def split(s,r,b=32):
    "for each of the two halves: fit mask (template inside the block), score mask"
    k,_=blocks(s,b); y,x=np.mgrid[:s[0],:s[1]]; inn=(y%b>=r)&(y%b<b-r)&(x%b>=r)&(x%b<b-r); return [((k==f)&inn,k!=f) for f in (0,1)]
def smooth(a,m,s): o=gf(m.astype(np.float32),s); return np.stack([gf(a[...,c]*m,s)/np.maximum(o,1e-4) for c in range(a.shape[2])],2)
