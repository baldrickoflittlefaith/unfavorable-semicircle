"""J of CHECKS.txt.  python3 -I -B analysis/lock-right/layers.py LOCK.f32 > analysis/lock-right/layers.txt"""
import sys, numpy as np
R=48000; x=np.fromfile(sys.argv[1],"<f4").reshape(-1,2).astype(float); n=20*R; t=np.arange(n)/R; W=np.hanning(n); f0=np.fft.rfftfreq(n,1/R)
print("start s | left: beat at 1500.00, at 1467.98 | right: the same. Times the median within 20 Hz")
for a in range(0,len(x)-n,n):
    o=[]
    for c in (0,1):
        d=np.abs(np.diff(x[a:a+n,c],append=0)); F=np.abs(np.fft.rfft((d-d.mean())*W))
        for q in (1500.,48000/32.698): b=np.abs(f0-q); o.append(F[b<.11].max()/max(np.median(F[(b>1)&(b<20)]),1e-12))
    print(f"{a//R:5d} | {o[0]:7.1f} {o[1]:7.1f} | {o[2]:7.1f} {o[3]:7.1f}")
