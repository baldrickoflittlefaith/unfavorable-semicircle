"""coordinator_check.py : separate check. RAPID: are frames 0 and 1 equal, and does the bar stand upright without the first? LOYAL and GEN also have one frame more than their picture needs: is it their first, shown twice?"""
import numpy as np, subprocess, glob, sys
def frames(f, n):
    p = subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip().split(",")[:2]; w,h = map(int,p)
    r = subprocess.run(["ffmpeg","-v","error","-i",f,"-an","-fps_mode","passthrough","-frames:v",str(n),"-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,h,w,3).astype(int)
for name in ("RAPID","LOYAL","GEN"):
    fs = [f for f in glob.glob("one-offs/**/*",recursive=True) if name in f.split("/")[-1] and f.endswith((".mkv",".webm",".mp4"))]
    for f in fs[:3]:
        a = frames(f, 40); d = np.abs(np.diff(a,axis=0)).reshape(len(a)-1,-1); print(name, a.shape, f.split(".")[-1], "| largest difference between neighbours, first 12:", d.max(1)[:12], "| equal pairs among 39:", int((d.max(1)==0).sum()))
c = np.fromfile("viewer/composites/one-offs/rapid.rgb",np.uint8); c = c[:len(c)//3*3].reshape(-1,3).astype(int); print("RAPID frames", len(c))
for skip in (0,1):
    b = c[skip:skip+250000]; b = b[:len(b)//500*500].reshape(-1,500,3).sum(2); lit = b > 600; rows = [r for r in lit if r.sum() > 5]
    print("first frame left out" if skip else "first frame kept", "| rows that begin white in column 0:", sum(bool(r[0]) for r in rows), "| rows whose last column is white:", sum(bool(r[-1]) for r in rows), "of", len(rows))
