"Two pictures: brill-b-rings.png and cipher-shifts.png. Run from the project folder."
import numpy as np,subprocess,re
from PIL import Image,ImageDraw,ImageFont
O="analysis/mnat-round2/links/";font=lambda s:ImageFont.load_default(s)
b=subprocess.run(["ffmpeg","-nostdin","-v","error","-i","one-offs/first-channel/♐BRILL B-mfcsGt2BZs8.mp4","-map","0:v:0","-vf","scale=in_color_matrix=bt601:flags=neighbor","-pix_fmt","rgb24","-f","rawvideo","-"],stdout=subprocess.PIPE).stdout
A=np.median(np.frombuffer(b,np.uint8).reshape(-1,50,50,3)[::30],0).astype("u1")
S=[(1,23),(14,12),(15,38),(19,26),(24,49),(32,0),(42,42),(43,36),(45,0),(48,24)]
im=Image.new("RGB",(1120,560),"white");im.paste(Image.fromarray(A).resize((550,550),0),(0,5))
for i,(y,x) in enumerate(S):
    P=np.full((7,7,3),255,"u1")
    for a in range(7):
        for c in range(7):
            u,v=y+a-3,x+c-3
            if 0<=u<50 and 0<=v<50:P[a,c]=A[u,v]
    im.paste(Image.fromarray(P).resize((105,105),0),(570+i%5*110,60+i//5*200));ImageDraw.Draw(im).text((570+i%5*110,170+i//5*200),"row %d, column %d"%(y,x),fill="black",font=font(11))
im.save(O+"brill-b-rings.png")
v=[float(m) for m in re.findall(r"moved back by \d: .*\((\d+\.\d)%\)",open(O+"cipher2.txt").read())];im=Image.new("RGB",(900,380),"white");d=ImageDraw.Draw(im)
for i,p in enumerate(v):
    y=34+i*36;d.text((10,y+4),"moved back by %d"%i,fill="black",font=font(16));w=(p/100)*620;d.rectangle((160,y,160+w,y+24),fill=(42,120,214) if i==3 else (170,170,170));d.text((168+w,y+4),"%.1f%%"%p,fill="black",font=font(16))
d.text((160,8),"Share of the 675 replaced signs that are signs of Windows-1252",fill="black",font=font(16));im.crop((0,0,900,34+36*len(v)+4)).save(O+"cipher-shifts.png")
