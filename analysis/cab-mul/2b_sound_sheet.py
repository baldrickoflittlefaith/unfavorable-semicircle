#!/usr/bin/env python3
"""Spectrogram sheet of the 19 sounds. python3 -I 2b_sound_sheet.py FOLDER_WITH_cab.npz_AND_cab_sym.npy"""
# waveform sheet of 19 sounds
import numpy as np,sys
from PIL import Image,ImageDraw
S=sys.argv[1]; d=np.load(S+"/cab.npz"); s=np.load(S+"/cab_sym.npy"); n=d["n"];o=d["off"]
im=Image.new("RGB",(1700,19*100),"white");dr=ImageDraw.Draw(im)
for k in range(19):
    i=int(np.where(s[n]==k)[0][0]); a=d["snd"][o[i]:o[i+1]].astype(float)
    N=512;w=np.hanning(N); F=np.array([np.abs(np.fft.rfft(a[j:j+N]*w)) for j in range(0,len(a)-N,53)]).T
    z=20*np.log10(F+1); z=np.clip((z-20)/90,0,1)[::-1]; z=z[:256].reshape(64,4,-1).max(1); 
    p=Image.fromarray((255*(1-z)).astype(np.uint8)).resize((z.shape[1],90)); im.paste(p,(40,k*100)); dr.text((5,k*100+30),chr(65+k),fill="red"); dr.text((5,k*100+50),str(n[i]),fill="blue")
    for t in range(0,56): dr.line((40+t*.1*16000/53,k*100+90,40+t*.1*16000/53,k*100+(98 if t%5==0 else 94)),fill="red")
im.save(S+"/w.png")
