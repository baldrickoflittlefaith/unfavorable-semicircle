# pictures_jpeg.png: the refinement bit of the brightness, 128x128, for the three picture clips
import numpy as np
from PIL import Image
W=Image.new('L',(1572,512),120)
for i,k in enumerate(('caf5ccfe','d7eb3980','06c77a84')):W.paste(Image.fromarray((np.load('jpeg/%s_refine.npy'%k)[:,:,0]*255).astype('u1')).resize((512,512),0),(i*530,0))
W.save('pictures_jpeg.png')
