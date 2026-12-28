"""The clip, DELOCK's first seconds, and both one after the other.   python -B mp3.py TMP"""
import sys, subprocess, os, numpy as np
T=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__)); SR=44100; c=np.load(T+"/clips.npz")["cd022736"].mean(1); D=np.load(T+"/D.npy").mean(1); OFF=49835; e=D[:len(c)-OFF]*1.83; g=np.zeros(SR)
def out(n,x): subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac",str(x.shape[1] if x.ndim>1 else 1),"-i","-","-b:a","192k",H+"/"+n],input=x.astype(np.float32).tobytes(),check=True)
out("clip.mp3",c); out("delock-first-2.9-seconds.mp3",e)
out("clip-then-delock.mp3",np.r_[c,g,np.zeros(OFF),e])                      # DELOCK placed where it falls under the clip
out("clip-left-delock-right.mp3",np.stack([c,np.r_[np.zeros(OFF),e]],1))
print("peaks",abs(c).max(),abs(e).max())
