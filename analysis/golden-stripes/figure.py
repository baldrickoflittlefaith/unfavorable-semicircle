"The figure.   python -B analysis/golden-stripes/figure.py PICS.npz OUTDIR"
from common import *
from PIL import Image
def lev(v): return np.clip(np.floor((v-128)/64+.5),0,2).astype(int)
i=Y<364; M=D[Y[i]][:,1152-XS]; a=lev(M[...,1]); u=lev(M[...,2]+(M[...,1]-M[...,0])/2)>0; P=np.where(a==0,0,np.where(a==1,np.where(u,2,1),np.where(u,4,3)))
im=[np.clip(v,0,255).astype(np.uint8) for v in (G[Y[i]][:,XS],M,COL[P])]; k=4; h=im[0].shape[0]*k; w=im[0].shape[1]*k; o=np.full((h,w*3+40,3),60,np.uint8)
for j,v in enumerate(im): o[:,j*(w+20):j*(w+20)+w]=np.kron(v,np.ones((k,k,1),np.uint8))
Image.fromarray(o).save(sys.argv[2]+"/fig-golden-stripes-rule.png")
