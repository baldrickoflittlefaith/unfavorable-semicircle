"""Colour of every frame (Y, U, V as stored, middle 34 x 34, median and mean without the darkest tenth) -> lock.npy, relock.npy, bring.npy (n x 3 x 2, float16)
   PY -B analysis/turned-cause/frames.py"""
import subprocess, glob, numpy as np
for name,pat,s in (("lock","one-offs/first-channel/*LOCK-P5V*.mkv",50),("relock","one-offs/second-channel/RELOCK-*.webm",50)):
    f=glob.glob(pat)[0]; p=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-an","-fps_mode","passthrough","-pix_fmt","yuv444p","-sws_flags","neighbor","-f","rawvideo","-"],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE); R=[]
    while True:
        b=p.stdout.read(7500*1000)
        if not b: break
        a=np.frombuffer(b,np.uint8).reshape(-1,3,50,50)[:,:,8:42,8:42].reshape(-1,3,34*34); q=np.sort(a,2); R.append(np.stack([np.median(q,2),q[:,:,116:-116].mean(2)],-1).astype(np.float16))
    R=np.concatenate(R); print(name,R.shape); np.save(f"analysis/turned-cause/{name}.npy",R)
