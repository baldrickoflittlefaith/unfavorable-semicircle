"""The 16 videos of BRINE joined, drawn at three row lengths. PYTHON -B analysis/brine-page/joined-width/draw.py OUT.png"""
import numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
J=np.concatenate([np.fromfile(f'viewer/composites/brine/{i}.rgb','u1').reshape(-1,3) for i in range(16)])
def pic(w,W=1000):
    H=int(np.ceil(len(J)/w)); r=np.arange(H)[:,None]*w+np.arange(W)[None]/W*w; i=np.minimum(np.floor(r+1e-9).astype(int),len(J)-1); return J[i]
F=ImageFont.truetype('/usr/share/fonts/noto/NotoSans-Regular.ttf',22); O=Image.new('RGB',(1040,3*(160*3+50)+10),(12,12,12)); d=ImageDraw.Draw(O)
for k,(w,t) in enumerate(((540.5,'540.5 '),(540.5405,'540.54 (one row within a video)'),(540.7,'540.7 (one row in the joined videos)'))):
    im=Image.fromarray(pic(w)[:160]).resize((1000,480),0); y=10+k*530; d.text((20,y),t,font=F,fill=(230,230,230)); O.paste(im,(20,y+34))
O.save(sys.argv[1])
