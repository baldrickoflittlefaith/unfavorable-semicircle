"""Separate check of DELOCK's still picture: average each half of the video and compare the dark parts.   python3 -I delock_halves.py VIDEO"""
import numpy as np, subprocess, sys
W=100; b=subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-an","-vf",f"fps=2,scale={W}:{W}:flags=neighbor","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
v=np.frombuffer(b,np.uint8).reshape(-1,W,W,3).astype(np.float32); m=len(v)//2; br=v.min(3).max(0)>110      # ever white
far=~br
for _ in range(5): far=far&np.roll(far,1,0)&np.roll(far,-1,0)&np.roll(far,1,1)&np.roll(far,-1,1)             # at least 5 pixels from white
A,B=v[:m].mean(0),v[m:].mean(0); print(len(v),"frames, dark pixels used",int(far.sum()))
c=lambda x,y:np.corrcoef(x,y)[0,1]
for n,p,q in(("brightness",A.mean(2),B.mean(2)),("red less green",A[...,0]-A[...,1],B[...,0]-B[...,1]),("blue less green",A[...,2]-A[...,1],B[...,2]-B[...,1])):
    s=[c(p[far],np.roll(q,(dy,dx),(0,1))[far]) for dy in range(-20,21) for dx in range(-20,21) if max(abs(dy),abs(dx))>4]
    print(f"{n}: halves agree {c(p[far],q[far]):.3f}; slid out of place, best of {len(s)}: {max(s):.3f}")
