# three 128-column 3-bit rasters, first two rolled so the vertical seam is the left edge. usage: panel3bit.py a.npy rollA b.npy rollB c.npy out.png
import sys,numpy as np
from PIL import Image
o=[]
for f,r in((sys.argv[1],int(sys.argv[2])),(sys.argv[3],int(sys.argv[4])),(sys.argv[5],0)):
    m=np.load(f).reshape(-1)[r:];m=m[:len(m)//128*128].reshape(-1,128)
    o.append(Image.fromarray((m*255).astype('u1')).resize((512,m.shape[0]*4),0))
s=Image.new('L',(1556,524),90)
for i,x in enumerate(o):s.paste(x,(i*522,0))
s.save(sys.argv[6])
a,b=[np.load(f).reshape(-1) for f in(sys.argv[1],sys.argv[3])]
c=sorted(((np.corrcoef(a[max(0,d):len(a)+min(0,d)],b[max(0,-d):len(b)-max(0,d)])[0,1],d) for d in range(-400,401)),reverse=True)[:6];print('best shift caf->d7 (pixels):',[(round(float(x),3),d) for x,d in c])
