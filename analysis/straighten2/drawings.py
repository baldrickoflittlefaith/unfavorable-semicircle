"""Generated training pictures (no outside source): shapes, bands, text, gradients, noise fields. drawings.py N OUTFOLDER"""
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
N,out=int(sys.argv[1]),sys.argv[2]; os.makedirs(out,exist_ok=True)
def col(r): return tuple(int(v) for v in (r.integers(0,256,3) if r.random()<.6 else r.choice([0,30,128,220,255],3)))
def noise(r,s,b):
    a=np.zeros((s,s,3)); 
    for k in range(b,9): 
        g=r.normal(size=(2**k//2+2,2**k//2+2,3))*2.**(-k*r.uniform(.6,1.4)); a+=np.stack([np.asarray(Image.fromarray(g[...,c].astype(np.float32)).resize((s,s),Image.BICUBIC)) for c in range(3)],-1)
    a=(a-a.mean((0,1)))/(a.std((0,1))+1e-9); M=r.normal(size=(3,3))*r.uniform(20,80); return np.clip(a@M+r.integers(40,216,3),0,255).astype(np.uint8)
for i in range(N):
    r=np.random.default_rng([99,i]); s=560; kind=r.integers(5)
    im=Image.fromarray(noise(r,s,r.integers(1,4))) if kind in (0,1) else Image.new('RGB',(s,s),col(r))
    if kind==2:
        y,x=np.mgrid[:s,:s]/s; t=r.uniform(0,np.pi); u=np.cos(t)*x+np.sin(t)*y; f=r.uniform(.5,14); w=(np.sin(2*np.pi*f*u+r.uniform(0,6))+1)/2; w=(w>.5)*1. if r.random()<.5 else w; im=Image.fromarray((np.array(col(r))*w[...,None]+np.array(col(r))*(1-w[...,None])).astype(np.uint8))
    d=ImageDraw.Draw(im)
    for _ in range(int(r.integers(0,40)) if kind!=1 else 0):
        a,b=r.integers(-60,s,2); w,h=(r.exponential(70,2)+4).astype(int); k=r.integers(6); c=col(r)
        if k==0: d.rectangle([a,b,a+w,b+h],fill=c)
        elif k==1: d.ellipse([a,b,a+w,b+h],fill=c,outline=col(r),width=int(r.integers(1,8)))
        elif k==2: d.line([a,b,*r.integers(0,s,2)],fill=c,width=int(r.integers(1,14)))
        elif k==3: d.polygon([tuple(v) for v in r.integers(0,s,(int(r.integers(3,7)),2))],fill=c) if r.random()<.3 else d.rectangle([a,b,a+w//5+2,b+h*3],fill=c)
        elif k==4: d.text((a,b),''.join(chr(int(v)) for v in r.integers(65,91,int(r.integers(1,12)))),fill=c,font=ImageFont.load_default(size=int(r.integers(14,150))))
        else: d.arc([a,b,a+w*2,b+h*2],0,int(r.integers(60,360)),fill=c,width=int(r.integers(2,20)))
    if r.random()<.3: im=im.filter(ImageFilter.GaussianBlur(float(r.uniform(1,8))))
    im.save(f'{out}/{i:04}.png')
