import numpy as np,sys
from PIL import Image,ImageDraw
S=sys.argv[1]; d=np.load(S+"/cab.npz"); s=np.load(S+"/cab_sym.npy"); n=d["n"];o=d["off"]
im=Image.new("RGB",(1700,19*100),"white");dr=ImageDraw.Draw(im)
for k in range(19):
    i=int(np.where(s[n]==k)[0][0]); a=d["snd"][o[i]:o[i+1]].astype(float)
    H=160;m=len(a)//H;x=a[:m*H]
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/16000)
    y0=k*100+95
    for lo,hi,c in((0,200,"blue"),(300,2000,"green"),(3000,8000,"red")):
        b=np.fft.irfft(F*((f>=lo)&(f<hi)),len(x)).reshape(m,H); e=20*np.log10(np.sqrt((b**2).mean(1))+1)
        dr.line([(40+j*3,y0-v) for j,v in enumerate(e)],fill=c)
    p=np.abs(x.reshape(m,H)).max(1)/32768*90
    dr.line([(40+j*3,y0-v) for j,v in enumerate(p)],fill="black")
    dr.text((5,k*100+30),chr(65+k),fill="red")
    for t in range(0,56): dr.line((40+t*30,k*100+95,40+t*30,k*100+(100 if t%5==0 else 97)),fill="red")
im.save(S+"/env.png")
