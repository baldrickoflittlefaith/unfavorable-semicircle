import numpy as np,sys
from PIL import Image,ImageDraw
S=sys.argv[1];z=np.load(S+"/meta.npz"); g=np.full((4096,3),128,np.uint8); g[z["mn"]]=z["mbg"].round()
print("missing",sorted(set(range(4096))-set(z["mn"].tolist())))
np.save(S+"/mulrgb.npy",g.reshape(64,64,3)); im=Image.fromarray(np.kron(g.reshape(64,64,3),np.ones((18,18,1),np.uint8)))
c=Image.new("RGB",(64*18+30,64*18+20),"white");c.paste(im,(30,20));d=ImageDraw.Draw(c)
for i in range(0,64,2): d.text((31+i*18,4),str(i),fill="black"); d.text((5,23+i*18),str(i),fill="black")
c.save(S+"/mulbig.png")
