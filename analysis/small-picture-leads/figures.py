"""Figures and the small pictures.  python -B figures.py   (project folder; needs numpy, Pillow, matplotlib for its font)"""
import numpy as np, matplotlib
from PIL import Image, ImageDraw, ImageFont
D="analysis/small-picture-leads/"; BG=(12,12,12); FG=(225,225,225); GR=(150,150,150); F=lambda s:ImageFont.truetype(matplotlib.get_data_path()+"/fonts/ttf/DejaVuSans.ttf",s)
R=np.fromfile("viewer/composites/one-offs/rapid.rgb",np.uint8).reshape(-1,3)[1:].reshape(500,500,3)[...,0]
def lay(w,adv=499,p0=1,n=23):
    "row r of the bar starts adv*r numbers into the run; a pixel is drawn only if its three numbers are known"
    L=3*w; H=(adv*(n-1)+76)//L+1; o=np.full((H,w,3),12,np.uint8); known=np.zeros((H,w),bool)
    for r in range(n):
        for c in range(74):
            p=adv*r+c-p0
            if p>=0 and p%3==0: y,x=divmod(p//3,w); o[y,x]=R[r,c:c+3]; known[y,x]=1
    return o,known
up=lambda a,k:Image.fromarray(a).resize((a.shape[1]*k,a.shape[0]*k),0)
for w in (148,74): o,k=lay(w); up(o,8).save(D+"rapid-bar-%d-wide.png"%w); print("%d wide: %d lines, %d pixels known of %d (%.1f%%)"%(w,len(o),k.sum(),k.size,100*k.mean()))
o,k=lay(148); q,_=lay(74); im=Image.new("RGB",(148*8+40,len(o)*8+len(q)*4+170),BG); d=ImageDraw.Draw(im); d.text((20,14),"Rows 0 to 22 of RAPID's bar as color pixels, 148 to a line (each square is one pixel)",FG,F(18)); im.paste(up(o,8),(20,46)); y=46+len(o)*8+14
d.text((20,y),"Dark: not in the video. The left edge of a line is unknown, so the first pixel shown is set at the edge.",GR,F(15)); d.text((20,y+34),"The same pixels, 74 to a line",FG,F(18)); im.paste(up(q,4),(20,y+66)); im.save(D+"rapid-bar.png")
L=np.fromfile("viewer/composites/one-offs/loyal.rgb",np.uint8).reshape(-1,3)[1:].reshape(256,256,3); Q=L[:128,:128]; k=4; im=Image.new("RGB",(128*k*2+60,128*k+100),BG); d=ImageDraw.Draw(im)
d.text((20,14),"LOYAL, top left quarter",FG,F(18)); im.paste(up(Q,k),(20,60)); d.text((20,38),"as it stands, 128 rows",GR,F(14)); x=40+128*k
d.text((x,38),"even rows only (0, 2, 4 ...)",GR,F(14)); im.paste(up(Q[::2],k),(x,60)); d.text((x,60+64*k-0),"",GR,F(14)); im.paste(up(Q[1::2],k),(x,60+64*k+24)); d.text((x,60+64*k+4),"odd rows only (1, 3, 5 ...)",GR,F(14)); im.save(D+"loyal-rows-apart.png")
up(Q[::2],8).save(D+"loyal-top-left-even-rows.png"); up(Q[1::2],8).save(D+"loyal-top-left-odd-rows.png")
