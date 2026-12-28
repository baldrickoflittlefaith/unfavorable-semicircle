# w.py: needs g.i16. Draws the waveform: python3 w.py START,SECONDS_PER_ROW,ROWS,OUT.png ...  (needs PIL, so no -I)
import sys,numpy as np
from PIL import Image,ImageDraw
x=np.memmap("g.i16","<i2","r")
def strip(t,dur,rows,name,W=1800,H=200):
    im=Image.new("RGB",(W,H*rows),"white"); d=ImageDraw.Draw(im)
    for r in range(rows):
        s=int((t+r*dur)*44100); a=x[s:s+int(dur*44100)]/64.
        d.line([(i*(W-1)/(len(a)-1),r*H+H-10-(v+5)*(H-20)/270) for i,v in enumerate(a)],fill="black")
        for b in (0,32,48,57,255): Y=r*H+H-10-(b+5)*(H-20)/270; d.line([(0,Y),(W,Y)],fill=(255,180,180)); d.text((2,Y-10),str(b),fill="red")
        d.text((60,r*H+2),"%.3f s"%(t+r*dur),fill="blue")
    im.save(name)
for t,dur,rows,n in [tuple(map(float,a.split(",")[:2]))+(int(a.split(",")[2]),a.split(",")[3]) for a in sys.argv[1:]]: strip(t,dur,rows,n)
