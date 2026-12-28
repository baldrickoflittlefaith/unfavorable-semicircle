# the two long clips: byte signs laid out 96 (425f50ca) and 48 (a77b5c54) to a row, around the place where planes.txt found rows
import numpy as np
from PIL import Image
Z=np.load('clips.npz')
for k,W,a,b in(('425f50ca',96,108000,122000),('425f50ca',48,108000,122000),('a77b5c54',48,68000,79000)):
    x=Z[k][1600:].astype(float);n=(b-a)//W*W;v=(x[a:a+n]>np.median(x[a:a+n])).reshape(-1,W);Image.fromarray((v*255).astype('u1')).resize((W*(6 if W==96 else 12),v.shape[0]*4),0).save('raw_%s_%d.png'%(k,W));print(k,v.shape)
