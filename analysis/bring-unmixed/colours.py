"""Mean colour of the middle of every frame, both copies (Y, U, V as stored) -> colours.npy. Single pixels only.  PY -B analysis/bring-unmixed/colours.py"""
import subprocess, glob, numpy as np
R=[]
for e in ("webm","mp4"):
    f=glob.glob("one-offs/second-channel/*BRING*."+e)[0]
    b=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-fps_mode","passthrough","-pix_fmt","yuv444p","-sws_flags","neighbor","-f","rawvideo","-"],stdin=subprocess.DEVNULL,capture_output=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,3,50,50); print(e,a.shape); m=np.median(a[:,:,8:42,8:42],axis=(2,3)); q=a[:,:,8:42,8:42].mean((2,3)); R.append(np.stack([m,q],-1).astype(np.float32))
n=min(map(len,R)); print("lengths",list(map(len,R))); np.save("analysis/bring-unmixed/colours.npy",np.stack([r[:n] for r in R]).astype(np.float16))
