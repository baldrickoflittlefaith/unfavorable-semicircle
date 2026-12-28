"""python3 -I overview.py WORK OUT.png CH [T0 T1]: one spectrogram strip per different soundtrack."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; from PIL import Image,ImageDraw
work,out,ch=sys.argv[1],sys.argv[2],int(sys.argv[3])
t0,t1=(float(sys.argv[4]),float(sys.argv[5])) if len(sys.argv)>4 else (0,370.4)
W,H=1850,110; im=Image.new('L',(W,H*12+20)); d=ImageDraw.Draw(im)
for r,n in enumerate(DISTINCT):
    x=f32(belt(n,work)[int(t0*SR):int(t1*SR),ch]); hop=max(64,int(len(x)/W/8)); s=spec(np.pad(x,(0,2048)),2048,hop)
    s=s[:len(s)//8*8].reshape(-1,8,1025).max(1) if len(s)>=W*4 else s
    e=np.unique(np.geomspace(3,1025,H+1).astype(int)); s=np.stack([s[:,a:b].max(1) for a,b in zip(e,e[1:])],1)
    p=np.clip((20*np.log10(s+1e-6)+30)/70,0,1)*255
    im.paste(Image.fromarray(p.T[::-1].astype(np.uint8)).resize((W,H-3)),(0,r*H)); d.text((3,r*H+2),f'BELT {n}',fill=255)
for q in range(0,11): d.text((int(q*W/10.4),H*12+5),f'{t0+(t1-t0)*q/10.4:.1f}s',fill=255)
im.save(out)
