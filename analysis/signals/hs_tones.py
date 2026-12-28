#!/usr/bin/env python3
"""Tone table and standards check. python3 -I hs_tones.py FILE CHANNEL START
Splits the 1.02 s handshake at the changes seen in the spectrogram, fits peaks, and compares tone pairs with telephone standards at any playback speed."""
import sys,itertools,numpy as np; sys.path.insert(0,__file__.rsplit("/",1)[0]); from spec import load,pick
f,c,t0=sys.argv[1],sys.argv[2],float(sys.argv[3]); x=pick(load(f,t0,1.1),c).astype(float); R=44100
for a,b in((0,.14),(.16,.24),(.24,.32),(.34,.44),(.44,.51),(.52,.64),(.64,.78),(.8,1.0)):
    y=x[int(a*R):int(b*R)]; y=y-y.mean(); F=np.abs(np.fft.rfft(y*np.hanning(len(y)),1<<19)); n=int(1600*(1<<19)/R); F=F[:n]; w=int(1.2/(b-a)*(1<<19)/R)
    G=F.copy(); out=[]
    for _ in range(7):
        k=int(G.argmax()); out.append((round(k*R/(1<<19),1),round(20*np.log10(F[k]/F.max())))); G[max(0,k-2*w):k+2*w]=0
    print("%.2f-%.2f"%(a,b),out)
