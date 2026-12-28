#!/usr/bin/env python3
"""Stacked spectrograms. python3 -I spec.py OUT.png FMAX NFFT 'file|channel|start|length|label' ...   channel: 0,1,d (left minus right)"""
import sys,subprocess,numpy as np
from PIL import Image,ImageDraw
def load(f,t,d,sr=44100):
    a=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-ss",str(t),"-t",str(d),"-i",f,"-map","0:a:0","-ar",str(sr),"-ac","2","-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2)
    return a
def pick(a,c): return a[:,0]-a[:,1] if c=="d" else a[:,int(c)]
if __name__=="__main__":
    out,fm,N=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); W,H=1400,230; J=sys.argv[4:]
    im=Image.new("RGB",(W+60,len(J)*(H+30)),"white"); dr=ImageDraw.Draw(im)
    for k,j in enumerate(J):
        f,c,t,d,l=j.split("|"); x=pick(load(f,float(t),float(d)),c); w=np.hanning(N); hop=max(1,(len(x)-N)//W)
        F=np.array([np.abs(np.fft.rfft(x[i:i+N]*w,4*N))[:int(fm*4*N/44100)] for i in range(0,len(x)-N,hop)]).T
        z=20*np.log10(F+1e-6); hi=np.percentile(z,99.7); z=np.clip((z-hi+55)/55,0,1)[::-1]; y=k*(H+30)
        im.paste(Image.fromarray((255*(1-z)).astype(np.uint8)).resize((W,H)),(50,y+14)); dr.text((52,y+1),f"{l}  from {t}s, {d}s long",fill="black")
        for q in range(0,int(fm)+1,int(fm/5)): dr.text((2,y+8+H*(1-q/fm)),str(q),fill="red")
        for s in range(11): dr.text((50+s*W/10,y+H+14),f"{float(t)+float(d)*s/10:.2f}",fill="blue")
    im.save(out)
