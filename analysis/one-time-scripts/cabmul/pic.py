import numpy as np,sys
from PIL import Image,ImageDraw
S=sys.argv[1]; g=np.load(S+"/cab_bw.npy").reshape(32,32); 
rgb=np.repeat(g[:,:,None],3,2).astype(np.uint8); miss=g==128; rgb[miss]=(230,60,60)
big=np.kron(rgb,np.ones((24,24,1),np.uint8)); im=Image.fromarray(big); 
c=Image.new("RGB",(24*32+30,24*32+20),"white"); c.paste(im,(30,20)); d=ImageDraw.Draw(c)
for i in range(32): d.text((32+i*24,4),str(i),fill="black"); d.text((5,24+i*24),str(i),fill="black")
c.save(S+"/cabbig.png")
