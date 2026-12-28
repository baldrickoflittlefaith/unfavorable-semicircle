#!/usr/bin/env python3
"""Decode clips to numpy. python3 -I 1_extract.py CLIP_FOLDER OUT.npz [workers]
Saves number, tweet id, median frame (50x50 RGB), how much the picture moves, frame count, L-R difference, sound at 16 kHz."""
import sys,re,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
def run(a): return subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1"]+a,capture_output=True).stdout
def one(f):
    m=re.search(r"♐\S+ (\d+)(?: - (\d+))?",f.stem)
    v=np.frombuffer(run(["-i",str(f),"-f","rawvideo","-pix_fmt","rgb24","-"]),np.uint8); v=v[:len(v)//7500*7500].reshape(-1,50,50,3)
    a=np.frombuffer(run(["-i",str(f),"-map","0:a:0?","-ar","16000","-ac","2","-f","s16le","-"]),np.int16); a=a[:len(a)//2*2].reshape(-1,2)
    med=np.median(v[::4],0).astype(np.uint8); mv=np.abs(v[8:].astype(int)-med).max() if len(v)>8 else -1
    return int(m[1]),int(m[2] or 0),med,int(mv),len(v),int(np.abs(a[:,0].astype(int)-a[:,1]).max()) if len(a) else -1,a[:,0].copy()
if __name__=="__main__":
    fs=sorted(Path(sys.argv[1]).glob("*.mp4")); w=int(sys.argv[3]) if len(sys.argv)>3 else 2
    with ThreadPoolExecutor(w) as p: r=sorted(p.map(one,fs),key=lambda t:t[0])
    snd=[t[6] for t in r]
    np.savez(sys.argv[2],n=[t[0] for t in r],id=[t[1] for t in r],img=np.stack([t[2] for t in r]),mv=[t[3] for t in r],nf=[t[4] for t in r],lr=[t[5] for t in r],
      off=np.cumsum([0]+[len(s) for s in snd]),snd=np.concatenate(snd))
    print(len(r),"clips",len(set(t[0] for t in r)),"numbers")
