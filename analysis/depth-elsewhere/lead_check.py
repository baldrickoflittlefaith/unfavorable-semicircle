# Written separately. Take 1.6 s pieces of BRINE (left mixed out of right to lose the hiss) and slide them along the whole joined DEPTH soundtrack, 4.2 hours.
# python -B analysis/depth-elsewhere/lead_check.py > analysis/depth-elsewhere/lead_check.txt (from the project folder)
import numpy as np, subprocess, glob
from scipy.signal import butter, sosfiltfilt, oaconvolve
SR=6000; bp=butter(4,(250,1700),"band",fs=SR,output="sos")
def dec(f): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-map","0:a:0","-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
def fit(y,p):
    p=p-p.mean(); n=len(p); c=oaconvolve(y,p[::-1],"valid"); q=np.cumsum(np.r_[0,y*y]); e=q[n:]-q[:-n]; return np.where(e>1e-4*e.max(),c/np.sqrt(np.maximum(e,1e-12)*(p@p)),0)
D=sosfiltfilt(bp,dec("one-offs/twitter/depth-joined/DEPTH concat full length-k77jUxAMAo0.mp4")[:,0]); print("DEPTH: %.2f hours"%(len(D)/SR/3600))
for n,ts in ((8,(98.9,101.3,103.6)),(2,(105.2,107.5)),(7,(84.0,86.3)),(9,(175.6,)),(1,(60,100)),(4,(60,100))):
    x=dec(glob.glob(f"brine/BRINE {n}-*.webm")[0]); L,R=x[:,0],x[:,1]
    for t in ts:
        s=slice(int((t-6)*SR),int((t+8)*SR)); a=(L[s]@R[s])/(L[s]@L[s]); m=sosfiltfilt(bp,R[s]-a*L[s])[6*SR:int(7.6*SR)]; o=sosfiltfilt(bp,R[s])[6*SR:int(7.6*SR)]
        v=fit(D,m); k=np.argsort(-abs(v))[:4000]; w=[]; 
        for i in k:
            if all(abs(i-j)>SR for j in w): w.append(i)
            if len(w)==4: break
        print(f"BRINE {n} at {t:6.1f} s: left taken out x{a:.2f} | best {abs(v).max():.3f} (without taking left out {abs(fit(D,o)).max():.3f}; played backwards {abs(fit(D,m[::-1])).max():.3f}) | best places in DEPTH, s: "+", ".join("%.2f (%.2f)"%(i/SR,abs(v[i])) for i in w),flush=True)
