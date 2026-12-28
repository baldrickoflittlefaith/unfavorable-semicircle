import numpy as np,sys
from PIL import Image
a=[np.load(f)['L'] for f in sys.argv[2:]];im=[]
for L in a:
    g=((L-L.min())/(L.max()-L.min())*255).astype('u1');im.append(np.pad(g,((0,0),(0,4)),constant_values=128))
im=np.concatenate(im,1);Image.fromarray(im).resize((im.shape[1]*4,im.shape[0]*4),0).save(sys.argv[1])
