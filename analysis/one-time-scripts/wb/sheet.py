import sys
from PIL import Image,ImageDraw
out,*fs=sys.argv[1:]
W=300;n=6
ims=[]
for f in fs:
    im=Image.open(f).convert('RGB'); im.thumbnail((W-6,W-20)); 
    if max(im.size)<150: im=im.resize((im.width*3,im.height*3),0)
    t=Image.new('RGB',(W,W),'white'); t.paste(im,(0,16)); ImageDraw.Draw(t).text((0,2),f[-46:],fill='black'); ims.append(t)
s=Image.new('RGB',(W*n,W*((len(ims)+n-1)//n)),'white')
for i,t in enumerate(ims): s.paste(t,(i%n*W,i//n*W))
s.save(out)
