import sys;sys.path.insert(0,'/tmp/work/hunt/creator')
from lib import *; import numpy as np
for s,v in by.items():
    a=np.array([[int(r[k] or 0) for k in 'rgb'] for r in v],float); n=len(a)
    if n<90: continue
    y=a-a.mean(0); m=1<<(2*n-1).bit_length(); ac=sum(np.fft.irfft(np.abs(np.fft.rfft(y[:,c],m))**2,m)[:n//3] for c in range(3)); ac/=ac[0]; ac*=n/np.arange(n,n-len(ac),-1)
    p=np.pad(ac,12,mode='reflect'); med=np.median(np.lib.stride_tricks.sliding_window_view(p,25),axis=1); rise=(ac-med)*n**.5; k=[i for i in np.argsort(-rise) if i>5][:6]
    print(s,n,'ac1-4',ac[1:5].round(2),'peaks',[(int(i),round(rise[i],1)) for i in k])
