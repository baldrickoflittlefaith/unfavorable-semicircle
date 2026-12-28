"""Line up two copies of a video frame by frame, by average colour.  python3 -I compare.py A.mp4 B.mp4 PICTURE.png"""
import subprocess,sys,numpy as np
from PIL import Image
def rd(p,t,crop=""):
    w=1; r=subprocess.run(["ffmpeg","-v","error","-i",p,"-an","-fps_mode","passthrough","-frames:v",str(t),"-vf",crop+"scale=1:1:flags=area,format=rgb24","-f","rawvideo","-"],capture_output=True); return np.frombuffer(r.stdout,np.uint8).reshape(-1,3).astype(float)
def fr(p,k):
    r=subprocess.run(["ffmpeg","-v","error","-i",p,"-an","-vf",f"select='gte(n,{k})',scale=200:200:flags=neighbor,format=rgb24","-frames:v","4","-f","rawvideo","-"],capture_output=True); return np.frombuffer(r.stdout,np.uint8).reshape(-1,200,200,3)
a,b=sys.argv[1:3]; x,y=rd(a,3000),rd(b,3000); print(x[:6].tolist(),y[:6].tolist())
m=lambda v:v-v.mean(0)
best=[]
for s in range(-400,401):
    p,q=(x[s:],y) if s>=0 else (x,y[-s:]); n=min(len(p),len(q)); best.append((float(np.corrcoef(m(p[:n]).ravel(),m(q[:n]).ravel())[0,1]),s,float(np.abs(p[:n]-q[:n]).mean())))
print("best alignments (likeness, shift, mean difference)",[tuple(round(v,3) for v in t) for t in sorted(best,reverse=True)[:3]])
Image.fromarray(np.concatenate([np.concatenate(list(fr(p,100)),1) for p in (a,b)],0)).save(sys.argv[3])
