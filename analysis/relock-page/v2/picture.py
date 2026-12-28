"""The picture measured again with separate code: each frame averaged to one pixel by ffmpeg, not by its middle colour.  python -B analysis/relock-page/v2/picture.py > .../picture.txt"""
import subprocess,glob,numpy as np
from PIL import Image
def fr(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-threads","1","-i",p,"-map","0:v:0","-fps_mode","passthrough","-vf","scale=1:1:flags=area","-pix_fmt","rgb24","-f","rawvideo","-"],capture_output=True).stdout,np.uint8).reshape(-1,3).astype(float)
R=fr(glob.glob("one-offs/second-channel/RELOCK*.webm")[0]); L=fr(glob.glob("one-offs/first-channel/*LOCK-P5*")[0]); n=len(R); cor=lambda a,b:np.corrcoef(a.ravel(),b.ravel())[0,1]
print("frames",n,len(L),"| colours %.4f brightness %.4f"%(cor(R,L),cor(R.mean(1),L.mean(1))),"| moved by one frame %.3f %.3f"%(cor(R[1:].mean(1),L[:-1].mean(1)),cor(R[:-1].mean(1),L[1:].mean(1))),"| over 3 levels",(abs(R.mean(1)-L.mean(1))>3).sum(),"largest %.1f"%abs(R.mean(1)-L.mean(1)).max())
r=R.mean(1); k=np.arange(60,400); q=np.array([cor(r[x:],r[:-x]) for x in k]); print("best distance",k[q.argmax()],"%.3f"%q.max(),"middle %.3f"%np.median(q)); [print("  rows apart",m,"%.2f a row"%(max(range(196*m,199*m),key=lambda x:cor(r[x:],r[:-x]))/m)) for m in (5,10,20,30)]
C=np.asarray(Image.open("sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).reshape(-1,3).astype(float)
print("which pixel of the 2022 copy does frame n show? floor(19/15 n + start): the 15 possible starts, likeness RELOCK / LOCK")
s=[(cor(R,C[np.minimum(np.floor(np.arange(n)*19/15+(j+.25)/15).astype(int),62499)]),cor(L,C[np.minimum(np.floor(np.arange(n)*19/15+(j+.25)/15).astype(int),62499)])) for j in range(15)]
for j,(x,y) in enumerate(s): print("  start %.2f: %.4f / %.4f"%((j+.25)/15,x,y))
j=int(np.argmax([x for x,_ in s])); i=np.floor(np.arange(n)*19/15+(j+.25)/15).astype(int); print("best start RELOCK %.2f, LOCK %.2f; pixels not shown"%((j+.25)/15,(int(np.argmax([y for _,y in s]))+.25)/15),62500-len(set(i)))
