from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,numpy as np;sys.path.insert(0,PROJECT + "/analysis/signals")
from spec import load
from PIL import Image,ImageDraw
im=Image.new("RGB",(1800,5*2*170),"white");d=ImageDraw.Draw(im)
f,c,t,o=sys.argv[1:5]
x=load(f,float(t),1.05)[:,int(c)];print(x.min(),x.max(),len(x))
h=np.histogram(x,40);print(h)
for r in range(10):
    a=int(r*.105*44100);b=int((r+1)*.105*44100);y=x[a:b];m=max(abs(x))
    d.line([(i*1800/(b-a),r*170+85-80*v/m) for i,v in enumerate(y)],fill="black")
    d.text((3,r*170+2),"%.3f"%(a/44100),fill="red");d.line((0,r*170,1800,r*170),fill="#ccc")
im.save(o)
