#!/usr/bin/env python3
"""Would round-number settings in a picture-to-sound program give the handshake's rows? python3 -I program_rows.py
Rows evenly spaced in pitch from LOW to HIGH with N rows (first to last row, or N equal bands). Must give the ratio 1.62713 within 0.0006 AND put a row on 70.143 Hz within 0.3 %. Three playback rates: as heard, x44100/48000, x48000/44100. Also straight-line (equal Hz) rows. Chance level: same test on 2000 random ladders."""
import numpy as np, itertools
LO=[1,5,8,10,15,16,16.352,20,25,27.5,30,32.703,40,50,55,60,65.4,80,100,110,150,200]; HI=[500,1000,2000,3000,4000,5000,6000,8000,10000,11025,12000,15000,16000,18000,20000,22000,22050,24000]
def hits(r,b):
    o=[]
    for sp in(1,44100/48000,48000/44100):
        for lo,hi in itertools.product(LO,HI):
            if hi<=lo*3: continue
            x=np.log(hi/lo)/np.log(r); n=round(x); 
            if n<3 or abs(np.log(hi/lo)/n-np.log(r))>.0006/r: continue
            k=np.log(b*sp/lo)/np.log(r); d=k-round(k)
            for nm,e in(("rows on both ends",0),("equal bands, middle",.5)):
                q=(d-e+.5)%1-.5
                if abs(q)*np.log(r)<.003: o.append((round(sp,4),lo,hi,n,nm))
    return o
print("settings tried",3*len(LO)*len(HI)*2,"hits:",hits(1.62713,70.143)); g=np.random.default_rng(0); c=[len(hits(1.55+.15*g.random(),70*np.exp(.48*g.random()))) for _ in range(2000)]; print("random ladders: mean hits %.2f, share with one or more %.2f"%(np.mean(c),np.mean(np.array(c)>0)))
print("rows per octave %.4f; semitones per row %.3f; rows per factor of ten %.3f"%(np.log(2)/np.log(1.62713),12*np.log2(1.62713),np.log(10)/np.log(1.62713)))
