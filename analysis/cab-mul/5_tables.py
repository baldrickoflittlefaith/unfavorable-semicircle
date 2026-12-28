#!/usr/bin/env python3
"""Write the value tables: python3 -I 5_tables.py META.npz TRANSCRIPT_DIR   (META: numbers, ids, sound hashes, background colours)
Sound -> byte readings come from 2_sounds.py; sound S is read by eye and by elimination, so it is marked medium."""
import sys,csv,collections,numpy as np
from pathlib import Path
z=np.load(sys.argv[1]);out=Path(sys.argv[2])
L="eeeeqcusnnuscesq?es"
AUD="BDFGIPRS"  # leading 0 audible
key=[k for k,_ in collections.Counter(z["ch"].tolist()).most_common()]
for s,name in(("c","cab"),("m","mul")):
    with open(out/f"{name}-values.csv","w",newline="") as f:
        w=csv.writer(f);w.writerow("number row col tweet_id sound bits hex letter confidence red green blue colour_class".split());W=32 if s=="c" else 64
        for n,i,h,b in zip(z[s+"n"],z[s+"id"],z[s+"h"],z[s+"bg"].round().astype(int)):
            k=key.index(h);l=L[k];hs=l=="?"
            if s=="c": c="black" if b[0]<128 else "white"
            else: c=next((q for q,p in(("orange",(253,155,0)),("light blue",(0,98,254)),("blue",(0,10,255)),("green",(0,88,0))) if np.abs(b-p).max()<=3),"mixed")
            w.writerow([n,n//W,n%W,i,chr(65+k),"" if hs else f"{ord(l):08b}","" if hs else f"{ord(l):02x}","" if hs else l,"handshake sound, no byte" if hs else "medium" if k==18 else "high",*b,c])
