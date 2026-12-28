#!/usr/bin/env python3
"""The one score that stood out: beat 0.529 for the 2007 song, backwards at speed 1.851. python3 -I song_followup.py SQEN SONG   All query pieces at that alignment, +-3 frames, speeds 1.82-1.88."""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,numpy as np; sys.path.insert(0,PROJECT + "/analysis/signals/part2"); from song_match import *
Q=query(sys.argv[1]); x=load(sys.argv[2],0,900,R)[:,0]; P0=spect(x,R/FR/2.); cum=np.hstack([np.zeros((len(P0),1)),np.cumsum(P0.astype(float),1)]); T=[]
for s in np.arange(1.82,1.8801,.002):
    t=np.arange(0,len(P0)-1,2*s); i=t.astype(int); c=np.vstack([np.zeros((1,20)),np.cumsum(bands(cum,s),0)]); j=np.minimum((t+2*s).astype(int),len(P0)); X=feat((c[j]-c[i])/(j-i)[:,None])
    o=ncc(Q,X,1); a,r,b=[v for v in o if v[0]==24*FR][0]; m=int(b[:int(30*FR)].argmax()); T.append((round(float(b[m]),3),round(s,3),m,[(u//FR,round(float(bb[max(0,m+u-a-3):m+u-a+4].max()),2),round(float(rr[max(0,m+u-a-3):m+u-a+4].max()),2)) for u,rr,bb in o if 0<=m+u-a]))
T.sort(reverse=True); print("best alignments: beat score, speed, frame, then (query second, beat, spectrum) for each piece in step"); [print(*t) for t in T[:4]]
