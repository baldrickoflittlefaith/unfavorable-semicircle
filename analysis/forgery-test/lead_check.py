# Written separately. Does each pixel of the account's LOCK turn into exactly the brightness stored in the video?   python3 lead_check.py > lead_check.txt
import numpy as np,subprocess,glob
from PIL import Image
f=[g for g in sorted(glob.glob("one-offs/first-channel/*LOCK-P5*")) if g.endswith(("webm","mkv","mp4"))][0]
w,h=map(int,subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip().strip(",").split(",")[:2])
F=w*h*3//2; p=subprocess.Popen(["ffmpeg","-v","error","-i",f,"-map","0:v:0","-fps_mode","passthrough","-pix_fmt","yuv420p","-f","rawvideo","-"],stdout=subprocess.PIPE); Y=[]
while len(b:=p.stdout.read(F))==F: Y.append(np.bincount(np.frombuffer(b[:w*h],"u1"),minlength=256).argmax())
Y=np.array(Y); A=np.asarray(Image.open(glob.glob("sources/**/june_22_LOCK_version.png",recursive=True)[0]).convert("RGB")).reshape(-1,3).astype(float)
n=len(Y); i=np.array([(38*k+10)//30 for k in range(n)])         # the frames kept, from had-the-originals
import itertools
best=None
for off in range(0,30):
    j=(38*np.arange(n)+off)//30
    if j.max()>=len(A): continue
    y=16+(65.481*A[j,0]+128.553*A[j,1]+24.966*A[j,2])/255; e=np.abs(np.rint(y)-Y); r=((e==0).mean(),off,int((e>0).sum()),int(e.max()))
    if best is None or r>best: best=r; J=j; E=y-Y
print(f"frames {n}, picture pixels {len(A)}, best line-up {best[1]}/30: exact brightness {best[0]:.5f}, wrong {best[2]}, worst {best[3]}; rounding error -> {np.abs(E).max():.3f} at most, spread {E[A[J].max(1)>40].std():.3f} (even spread over a rounding step is 0.289)")
lit=A[J].max(1)>40; y=16+(65.481*A[J,0]+128.553*A[J,1]+24.966*A[J,2])/255
rng=np.random.default_rng(1)
for m in (1,2,3):
    B=np.clip(A[J]+rng.integers(-m,m+1,(n,3)),0,255); yy=16+(65.481*B[:,0]+128.553*B[:,1]+24.966*B[:,2])/255; print(f"  same picture changed by up to {m} level(s) at random: lit pixels with exact brightness {(np.rint(yy)==Y)[lit].mean():.3f}")
print("  account, lit pixels with exact brightness %.5f of %d"%((np.rint(y)==Y)[lit].mean(),lit.sum()))
