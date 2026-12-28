#!/usr/bin/env python3
"""Spectrogram + level sheet of the season clips. python3 -I clip_sheet.py noise.pkl SEASON OUT.png [FMAX]   10 s at most, half-second ticks, blue line = level (60 dB range)"""
import sys,pickle,numpy as np
from PIL import Image,ImageDraw
d=pickle.load(open(sys.argv[1],"rb")); s=int(sys.argv[2]); fm=float(sys.argv[4]) if len(sys.argv)>4 else 4000
L=[(k,o) for k,o in d.items() if s in o["seasons"]]; W=1400; h=90; im=Image.new("RGB",(W+70,h*len(L)),"white"); dr=ImageDraw.Draw(im); N=1024; H=315  # 7.14 ms
for q,(k,o) in enumerate(L):
    x=o["a"][:,0].astype(float)[:441000]; F=np.array([np.abs(np.fft.rfft(x[i:i+N]*np.hanning(N),4*N))[:int(fm*4*N/44100)] for i in range(0,len(x)-N,H)]).T
    z=20*np.log10(F+1e-5); hi=np.percentile(z,99.5); z=np.clip((z-hi+60)/60,0,1)[::-1]; im.paste(Image.fromarray((255*(1-z)).astype(np.uint8)).resize((min(W,z.shape[1]),h-14)),(60,q*h))
    e=20*np.log10(np.sqrt([(x[i:i+N]**2).mean() for i in range(0,len(x)-N,H)])+1e-5); e=np.clip((e-e.max()+60)/60,0,1)
    dr.line([(60+i,q*h+(h-14)*(1-v)) for i,v in enumerate(e)],fill="blue"); dr.text((2,q*h+20),k[:6],fill="red"); dr.text((2,q*h+36),"x%d"%o["count"],fill="black")
    for t in range(21): dr.line((60+t*70,q*h+h-14,60+t*70,q*h+h-8),fill="red")
im.save(sys.argv[3])
