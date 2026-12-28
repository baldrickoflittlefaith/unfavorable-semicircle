import json,numpy as np
from PIL import Image,ImageDraw
R='viewer/composites/one-offs/'
import os
print(os.listdir(R)[:50])
W=dict(lock=[197.4],per=[46],quot=[],relock=[197.4])
W['brill-49999-long']=[789.4]; W['n-brill']=[1200,1000]; W['rapid']=[498,499]; W['harvest']=[750]; W['golden']=[769.5,1540]
W['jalvinsach']=[995,1000]; W['stem']=[1000]; W['diagonal']=[410,210]; W['bring']=[147,73.8]; W['fold']=[37]; W['hull']=[]; W['love']=[]; W['crimp']=[42]; W['redloc']=[]; W['max-tend']=[]; W['lanyard']=[]; W['limit']=[]; W['wingset']=[]; W['retio']=[];W['holdout']=[]; W['brill-b']=[]; W['delock']=[]; W['recover']=[]; W['upright']=[];W['crem']=[]
ims=[]
for k,ws in W.items():
    a=np.fromfile(R+k+'.rgb',np.uint8).reshape(-1,3); n=len(a)
    for w in ws or [round(n**.5)]:
        h=int(n/w); 
        s=np.round(np.arange(h)*w).astype(int); iw=int(w)
        im=a[np.minimum(s[:,None]+np.arange(iw),n-1)]
        i=Image.fromarray(im); z=min(330/i.width,300/i.height); i=i.resize((max(1,int(i.width*z)),max(1,int(i.height*z))),0 if z>1 else 1)
        c=Image.new('RGB',(340,325),(60,60,60)); c.paste(i,(5,20)); ImageDraw.Draw(c).text((5,4),f'{k} n={n} w={w}',fill='white'); ims.append(c)
C=6; S=Image.new('RGB',(340*C,325*((len(ims)+C-1)//C)))
for j,c in enumerate(ims): S.paste(c,(340*(j%C),325*(j//C)))
S.save('/tmp/work/wa/s.png')
