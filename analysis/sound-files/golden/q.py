# q.py: needs g.i16. Average spectrum of the stretches that never clip (quiet.png) and of those that hit full scale (loud.png).
import numpy as np
from PIL import Image,ImageDraw
x=np.memmap("g.i16","<i2","r"); N=1<<16; w=np.hanning(N); P=0; L=0; n=0; m=0
for i in range(0,len(x)-N,N):
    s=x[i:i+N].astype("f8")/64
    if s.min()>8 and s.max()<150 and s.std()>5: P=P+np.abs(np.fft.rfft((s-s.mean())*w))**2; n+=1
    elif s.max()>250: L=L+np.abs(np.fft.rfft((s-s.mean())*w))**2; m+=1
f=np.fft.rfftfreq(N,1/44100); print(n,m)
def plot(xs,ys,name):
    W,H=1800,400; im=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(im); y0,y1=ys.min(),ys.max(); x1=xs[-1]
    d.line([(float(a/x1*(W-1)),float(H-20-(b-y0)/(y1-y0)*(H-40))) for a,b in zip(xs,ys)],fill="black")
    for k in range(0,int(x1),50): X=k/x1*(W-1); d.line([(X,H-12),(X,H)],fill="red"); d.text((X,2),str(k),fill="red")
    d.text((900,14),"%s y %.0f..%.0f"%(name,y0,y1),fill="blue"); im.save(name)
for nm,Q,k in (("quiet.png",P,n),("loud.png",L,m)):
    k=max(k,1); db=10*np.log10(Q/k+1e-9); sel=f<1000; plot(f[sel],db[sel],nm)
    # edge: average level in 5 Hz steps
    print(nm,[(int(a),round(float(db[(f>=a)&(f<a+5)].mean()),1)) for a in range(40,240,5)])
