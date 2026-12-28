#!/usr/bin/env python3
"""Hours and hours with sound. python3 -I sound_hours.py LIST.txt   4 kHz, both channels; a second has sound if its peak is over 10 of 32768 (-70 dB)."""
import sys,subprocess,numpy as np
T=S=0
for f in open(sys.argv[1]).read().splitlines():
    p=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:a:0","-ar","4000","-ac","2","-f","s16le","-"],stdout=subprocess.PIPE); t=s=0
    while True:
        d=p.stdout.read(16000*600)
        if not d: break
        x=np.frombuffer(d[:len(d)//16000*16000],np.int16).reshape(-1,8000); t+=len(d)/16000; s+=int((np.abs(x.astype(int)).max(1)>10).sum())
    T+=t; S+=s; print(f.rsplit("/",1)[-1][:30],"%.0f s, with sound %d s"%(t,s),flush=True)
print("total %.2f h, with sound %.2f h"%(T/3600,S/3600))
