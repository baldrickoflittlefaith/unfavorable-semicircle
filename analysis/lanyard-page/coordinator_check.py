"""coordinator_check.py MP4 : written apart. Frames 14 to 449 of the 2023 archive's LANYARD.
1. Median change on arriving, by frame number modulo 2, 3, 4 and 5 (a fixed distance shows as one low class).
2. The return: keep one frame of each repeat, compare every picture with the one N later, against the mean of the neighbouring distances; the same with the pictures in 200 random orders."""
import subprocess, sys, numpy as np
f = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",sys.argv[1],"-f","rawvideo","-pix_fmt","gray","-"],capture_output=True).stdout,np.uint8).reshape(-1,50,50).astype(float)[14:450]
d = np.abs(np.diff(f,axis=0)).mean((1,2)); n = np.arange(15,15+len(d)); print(len(f),"frames")
for m in (2,3,4,5): print("modulo",m,[round(float(np.median(d[n%m==r])),1) for r in range(m)])
p = f[np.r_[True, n%3!=1]]; print(len(p),"pictures"); p = p.reshape(len(p),-1); p = p-p.mean(0); p /= np.sqrt((p**2).sum(1))[:,None]
def prof(q):
    c = q@q.T; return np.array([np.diag(c,k).mean() for k in range(1,131)])
a = prof(p); rng = np.random.default_rng(1); r = np.array([prof(p[rng.permutation(len(p))]) for _ in range(200)])
top = [k+1 for k in range(3,129) if a[k]==a[max(0,k-6):k+7].max()]
print("peaks at distances (pictures):",[(k,round(float(a[k-1]),3)) for k in top]); print("chance: highest at any distance, 95%% and most: %.3f %.3f"%(np.quantile(r.max(1),.95),r.max()))
