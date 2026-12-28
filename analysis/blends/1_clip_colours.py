#!/usr/bin/env python3
"""One colour per clip from a middle keyframe-side frame, background only. python3 -I 1_clip_colours.py CLIP_FOLDER OUT.npz [workers]
Saves the clip stem and the median RGB of the frame's border (letters sit in the middle) and of the whole frame, plus Y,U,V medians."""
import sys,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
def one(f):
    r=subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",str(f),"-map","0:v:0","-frames:v","1","-pix_fmt","yuv444p","-f","rawvideo","-"],capture_output=True).stdout
    n=len(r)//3; s=int(round(n**.5))
    if s*s!=n or n==0: return f.stem,s,[-1]*3,[-1]*3
    a=np.frombuffer(r[:3*n],np.uint8).reshape(3,s,s).astype(float); e=max(2,s//12); m=np.ones((s,s),bool); m[e:-e,e:-e]=0
    return f.stem,s,[np.median(a[c][m]) for c in range(3)],[np.median(a[c]) for c in range(3)]
if __name__=="__main__":
    fs=sorted(p for p in Path(sys.argv[1]).rglob("*") if p.suffix in(".mp4",".webm",".mkv"))
    with ThreadPoolExecutor(int(sys.argv[3]) if len(sys.argv)>3 else 2) as p: r=list(p.map(one,fs))
    b,w=(np.array([t[k] for t in r]) for k in(2,3))
    np.savez_compressed(sys.argv[2],stem=[t[0] for t in r],size=[t[1] for t in r],border=b,whole=w); print(len(r),"clips, failed",(b[:,0]<0).sum())
