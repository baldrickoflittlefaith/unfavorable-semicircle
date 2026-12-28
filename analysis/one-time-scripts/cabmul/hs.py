import numpy as np,sys,subprocess,glob
from PIL import Image,ImageDraw
S=sys.argv[1];T=sys.argv[2]
im=Image.new("RGB",(1600,1650),"white");dr=ImageDraw.Draw(im)
for r,(n,name) in enumerate(((6,"H 6"),(19,"S 19"),(2,"F 2"),(34,"B 34"),(48,"O 48"))):
    f=glob.glob(f"{T}/CAB series/*CAB {n} - *")[0]
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar","44100","-ac","2","-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2)[:,0]
    N=2048;w=np.hanning(N);h=147
    F=np.array([np.abs(np.fft.rfft(a[j:j+N]*w)) for j in range(0,len(a)-N,h)]).T
    z=20*np.log10(F+1e-3); z=z[:640].reshape(320,2,-1).mean(1); z-=np.median(z,1)[:,None]*.7; lo,hi=np.percentile(z,[30,99]); z=np.clip((z-lo)/(hi-lo),0,1)[::-1]
    im.paste(Image.fromarray((255*(1-z)).astype(np.uint8)),(40,r*330)); dr.text((2,r*330+100),name,fill="red")
    for t in range(0,51): dr.line((40+t*30,r*330+320,40+t*30,r*330+(329 if t%5==0 else 325)),fill="red")
im.save(S+"/hs.png")
