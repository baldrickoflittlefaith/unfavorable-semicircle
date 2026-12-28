"""The two figures.  python -B figures.py WORK   (WORK holds halves.npz from loyal_search.py)"""
import sys, numpy as np, matplotlib
from PIL import Image, ImageDraw, ImageFont
from loyal_lib import Q
D="analysis/woven-and-bar/"; BG=(12,12,12); FG=(225,225,225); GR=(160,160,160); F=lambda s:ImageFont.truetype(matplotlib.get_data_path()+"/fonts/ttf/DejaVuSans.ttf",s)
Z=np.load(sys.argv[1]+"/halves.npz"); up=lambda a,k:Image.fromarray(np.clip(a,0,255).astype(np.uint8)).resize((a.shape[1]*k,a.shape[0]*k),0); show=lambda a:128+a/np.abs(a).std()*45
im=Image.new("RGB",(1240,960),BG); d=ImageDraw.Draw(im); d.text((20,12),"LOYAL, top left quarter: even rows (top) and odd rows (bottom)",FG,F(18))
for i,(p,r,n) in enumerate((("PA","RA","even"),("PB","RB","odd"))):
    m=np.repeat(Q[i::2],2,0)
    for j,(a,t) in enumerate(((m,n+" rows, each drawn twice"),(show(Z[p]),n+" rows, blurred to 2 pixels"),(show(Z[r]),n+" rows, sharpening undone (failed its test)"))): d.text((20+j*404,44+i*450),t,GR,F(13)); im.paste(up(a,3),(20+j*404,66+i*450))
im.save(D+"loyal-halves.png")
R=np.fromfile("viewer/composites/one-offs/rapid.rgb",np.uint8).reshape(-1,3)[1:].reshape(500,500,3)[...,0]
im=Image.new("RGB",(1000,940),BG); d=ImageDraw.Draw(im); d.text((20,12),"RAPID's bar, columns 0 to 79, each number one square",FG,F(18))
d.text((20,44),"rows 0 to 22: color pixels, a pattern of three numbers",GR,F(14)); im.paste(up(R[:23,:80],12),(20,66)); d.text((20,352),"rows 46 to 91: no pattern of three; columns 75 and 76 (between the orange marks) are white in nearly every row",GR,F(14)); im.paste(up(R[46:92,:80],12),(20,374+6))
for x in (75,77): d.line((20+x*12,374,20+x*12,380),(255,150,40),3); d.line((20+x*12,932,20+x*12,939),(255,150,40),3)
im.save(D+"rapid-rows-46-91.png")
