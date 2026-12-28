"""What becomes of JALVINSACH if its first 900 pixels (the frames of 574016) are taken out? From the project folder:
python3 -B analysis/jalvinsach-first-row/check.py"""
import sys; sys.path.insert(0,"analysis/jalvinsach-whole")
import numpy as np; from common import J,H,GRID,shifts
from PIL import Image,ImageDraw,ImageFont
f=J.reshape(-1,3); lit=(J>=50).any(2)
def marks(L,rows,lo=-40,hi=40):
    s,z=shifts(L.astype(int),H,lo,hi,rows=rows); T=np.tile(H,5); n=t=0
    for r,k in zip(rows,s): n+=L[r][np.roll(T,k)[700:1700]==1].sum(); t+=L[r].sum()
    return n/t,int(np.median(s))
def grid(L): m=L.mean(0); k=[m[c::12].mean() for c in range(12)]; return int(np.argmax(np.abs(np.array(k)-np.mean(k))))+1
print("frames",len(f),"= 1000 x",len(f)/1000)
print("as posted: rows 2 to 29, dots under white marks %.3f, middle shift %d; grid column %d"%(*marks(lit,range(1,29)),grid(lit[1:])))
c=f[900:][:249000].reshape(249,1000,3); l=(c>=50).any(2)
print("900 taken out: rows left %.1f; dots under white marks %.3f, middle shift %d; grid column %d"%((len(f)-900)/1000,*marks(l,range(1,28),60,140),grid(l[1:])))
print("whole row taken out: 249 rows; nothing else moves")
print("row 1: share lit %.2f; rows 2 to 29 %.3f; share of its first 900 pixels under white marks %.2f (all white marks: %.2f)"%(lit[0].mean(),lit[1:29].mean(),lit[0][:900][np.tile(H,2)[:900]==1].sum()/lit[0][:900].sum(),H.mean()))
F=ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Regular.ttf",17) if __import__("os").path.exists("/usr/share/fonts/noto/NotoSans-Regular.ttf") else ImageFont.load_default(17)
P=[("As posted: the first row, then the picture",J[:45]),("First 900 pixels taken out, rows of 1,000 kept: everything stands 100 columns further right",c[:45]),("Whole first row taken out: the picture is unchanged",J[1:46])]
im=Image.new("RGB",(1000,3*(45*4+34)),"white"); d=ImageDraw.Draw(im)
for i,(t,a) in enumerate(P): y=i*(45*4+34); d.text((2,y+5),t,fill="black",font=F); im.paste(Image.fromarray(a.astype(np.uint8)).resize((1000,180),0),(0,y+30))
im.save("analysis/jalvinsach-first-row/three.png")
