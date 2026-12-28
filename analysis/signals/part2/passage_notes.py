#!/usr/bin/env python3
"""The steady notes in HARVEST's repeated passage. python3 -I passage_notes.py harvest_avg_average.wav OUT.png   Low-frequency spectrogram and, every 0.5 s, the strongest peaks below 610 Hz."""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,numpy as np; sys.path.insert(0,PROJECT + "/analysis/signals"); from spec import load; from PIL import Image,ImageDraw
R=4410; x=load(sys.argv[1],0,40,R)[:,0].astype(float); N=2205; w=np.hanning(N); G=np.array([np.abs(np.fft.rfft(x[i:i+N]*w,4*N)) for i in range(0,len(x)-N,110)]); f=np.fft.rfftfreq(4*N,1/R)
g=20*np.log10(G[:,f<620].T+1e-3); hi=np.percentile(g,99.7); im=Image.new("RGB",(1480,660),"white"); im.paste(Image.fromarray((255*(1-np.clip((g[::-1]-hi+40)/40,0,1))).astype(np.uint8)).resize((1420,620)),(50,10)); d=ImageDraw.Draw(im)
for v in range(0,620,50): d.text((8,624-v),str(v),fill="red")
for s in range(0,36,2): d.text((50+1420*(s*R-N/2)/110/len(G),634),str(s),fill="blue")
im.save(sys.argv[2])
for i in range(0,len(G),20):
    a=G[i:i+5].mean(0)[f<612]; p=[k for k in range(8,len(a)-1) if a[k]>a[k-1] and a[k]>=a[k+1]]; p=sorted(p,key=lambda k:-a[k])[:5]; print("%5.1f s"%((i*110+N/2)/R),"  ".join("%6.1f (%2.0f dB)"%(f[k],20*np.log10(a[k]/a.max())) for k in p))
