"""Draws speckle.png.   python3 -I analysis/speckle/picture.py PICS.npz"""
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFont
Z=np.load(sys.argv[1]); G=Z["GOLDEN"].astype(int); D=Z["DUAL"].reshape(-1,3).astype(int); g=G.reshape(-1,3)
o=(np.abs(g-np.roll(g,1,0)).max(1)>40)&(np.abs(g-np.roll(g,-1,0)).max(1)>40)&(np.ptp(g,axis=1)>40)&(np.abs(g-D).max(1)<=6); print("points",o.sum())
im=Image.new("RGB",(1640,860),(24,24,24)); d=ImageDraw.Draw(im); f=ImageFont.load_default(22)
base=Image.fromarray((G*.22).clip(0,255).astype(np.uint8)); b=ImageDraw.Draw(base)
for i in np.flatnonzero(o): y,x=divmod(int(i),769); b.ellipse((x-3,y-3,x+3,y+3),fill=tuple(D[i].tolist()))
im.paste(base,(20,60)); d.text((20,20),"GOLDEN, darkened, with DUAL's points enlarged",font=f,fill="white")
for n,(k,t,y,x) in enumerate((("LOCK","LOCK: random noise",60,60),("GOLDEN","GOLDEN: few colors",100,100),("HARVEST","HARVEST: perhaps few colors",400,300),("CFO","CFO: random noise",100,130))):
    c=Image.fromarray(Z[k][y:y+90,x:x+90].clip(0,255).astype(np.uint8)).resize((360,360),0); X,Y=820+(n%2)*400,60+(n//2)*410; im.paste(c,(X,Y)); d.text((X,Y-32),t,font=f,fill="white")
im.save("analysis/speckle/speckle.png",optimize=True)
im.crop((20,60,789,829)).save("analysis/speckle/golden-points.png",optimize=True)   # the left part alone, for the page on GOLDEN
