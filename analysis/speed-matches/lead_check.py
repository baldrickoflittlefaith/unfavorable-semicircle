# Written separately from clean.py. Stretch a piece of CLEAN 0's left channel by many factors and see where it fits the later stretch.
# Run from the project folder: PYTHON -B analysis/speed-matches/lead_check.py > analysis/speed-matches/lead_check.txt
import numpy as np, subprocess, glob
from scipy.signal import fftconvolve
SR=6000
f=glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/♐CLEAN 0-*.webm")[0]
x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-map","0:a:0","-af","pan=mono|c0=c0","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
def best(a0,a1,b0,b1,r):
    a=x[int(a0*SR):int(a1*SR)]; p=np.interp(np.arange(int(len(a)*r))/r,np.arange(len(a)),a); p=p-p.mean(); y=x[int(b0*SR):int(b1*SR)]
    c=fftconvolve(y,p[::-1],"valid"); s=np.cumsum(np.r_[0,y]); q=np.cumsum(np.r_[0,y*y]); n=len(p); e=q[n:]-q[:-n]-(s[n:]-s[:-n])**2/n
    v=np.where(e>1e-3*e.max(),c/np.sqrt(np.maximum(e,1e-9)*(p@p)),0); return v.max(),b0+v.argmax()/SR
for name,(a0,a1),(b0,b1),R in (("0:11 stretch in the 0:42 stretch",(12,14.5),(41,86),(1,2,3,3.8,3.95,4,4.0013,4.05,4.2,5,6)),("0:42 stretch in the last sound",(50,56),(724,1057),(4,6,7,7.6,7.75,7.81,7.87,8,9))):
    print(name); [print("  %.4f times slower: %.3f at %.2f s"%((r,)+best(a0,a1,b0,b1,r))) for r in R]
