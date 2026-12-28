"Mixed rows close up: DUAL's row above GOLDEN's.   python -B analysis/golden-stripes/look.py PICS.npz OUTDIR"
from common import *
from PIL import Image
import numpy as np
rows=[293,307,331,361,191,217,235,243,311,325,341]; k=4; out=[]
for y in rows:
    out+= [np.repeat(D[y][None,386:769],8//k*2,0), np.repeat(D[y+1][None,386:769],2,0) , np.repeat(np.repeat(G[y,387:769:2],2,0)[None],6,0)[:, :382], np.full((3,383,3),60)]
out=[o if o.shape[1]==383 else np.concatenate([np.zeros((len(o),383-o.shape[1],3)),o],1) for o in out]
a=np.clip(np.concatenate(out),0,255).astype(np.uint8); Image.fromarray(np.kron(a,np.ones((k,k,1),np.uint8))).save(sys.argv[2]+"/look.png")
