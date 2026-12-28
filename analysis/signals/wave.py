#!/usr/bin/env python3
"""Handshake waveform numbers: python3 -I wave.py 'file|channel|start|length'  -> per 40 ms: level dB, DC, clip share, strongest three peaks below 1500 Hz"""
import sys,numpy as np; sys.path.insert(0,__file__.rsplit("/",1)[0]); from spec import load,pick
for j in sys.argv[1:]:
    f,c,t,d=j.split("|"); x=pick(load(f,float(t),float(d)),c); print(f.rsplit("/",1)[1],"peak",abs(x).max()); N=1764
    for i in range(0,len(x)-N,N):
        y=x[i:i+N].astype(float); F=np.abs(np.fft.rfft((y-y.mean())*np.hanning(N),16*N)); F=F[:int(1500*16*N/44100)]; p=[k for k in range(1,len(F)-1) if F[k]>F[k-1] and F[k]>F[k+1]]; p=sorted(p,key=lambda k:-F[k])[:4]
        print("%.2f"%(float(t)+i/44100),"%5.1f dB"%(20*np.log10(y.std()+1e-6)),"dc %+.3f"%y.mean(),"clip %.2f"%np.mean(abs(y)>.98*abs(x).max()),[(round(k*44100/16/N),round(F[k]/F.max(),2)) for k in p])
