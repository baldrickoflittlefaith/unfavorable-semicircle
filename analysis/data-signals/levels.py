"""Cuts one channel at 44,100 a second into the passes of det.py: speeds 1/16 to 16. each(x, speeds) gives (speed, start in seconds, findings) for every block."""
import numpy as np
from scipy.signal import firwin,fftconvolve
import det
HB=firwin(63,.46).astype(np.float32)
def half(x):return fftconvolve(x,HB,"same")[::2].astype(np.float32) if len(x)>200 else x[::2]
def each(x,speeds=(16,8,4,2,1,.5,.25,.125,.0625),BL=24.,HOP=16.,quiet=3e-5,fast=False):
    lv={4:x};y=x;s=4
    while s>min(speeds):y=half(y);s/=2;lv[s]=y
    for sp in speeds:
        y=lv[min(sp,4)];R=11025*4/max(sp,4) if sp>4 else 11025.;n=int(BL*R);h=int(HOP*R);sr=R*sp
        for i in range(0,max(1,len(y)-n+h),h):
            b=y[i:i+n]
            if len(b)<R*1.5 or np.abs(b).max()<quiet:continue
            r=det.analyse(b,R,fast)
            if r:yield sp,i/sr,r
