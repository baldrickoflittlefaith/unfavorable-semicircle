"""Which way of reading a program's bytes looks like RELOCK's even noise? Controls sent through the supposed chain (control.py). python -B readings.py > readings.txt"""
from lib import *
from sections import side
np.set_printoptions(linewidth=200,precision=2,suppress=True)
def f(h,a,b):
    x=side(h,a,b); x=x-x.mean(1,keepdims=True); N=2*x.shape[1]; F=np.fft.rfft(x,N); r=np.fft.irfft(abs(F)**2)[:,:11]; r/=r[:,:1]; c=np.fft.irfft(F[0]*np.conj(F[1]))/np.sqrt((x[0]**2).sum()*(x[1]**2).sum()); k=(x**4).mean(1)/x.var(1)**2-3
    return "likeness with the values 1 to 10 further on, left %s | left with right, -2 to 2: %s | kurtosis %.2f %.2f"%(r[0,1:],np.r_[c[-2:],c[:3]],k[0],k[1])
for nm,n,a,b in (("DOOM3.exe, bytes, sides in turn","ctl-doom_h.npy",5,100),("DOOM3.exe, bytes, each side by itself","ctl-dm_h.npy",5,100),("DOOM3.exe, 16 bits, sides in turn","ctl-dq_h.npy",5,100),("node.exe (64 bits), 16 bits, sides in turn","ctl-nq_h.npy",5,100),("random, bytes","ctl-rn_h.npy",5,100),("random, 16 bits","ctl-rq_h.npy",5,100),
 ("RELOCK 45 to 228 s","h.npy",45,228),("RELOCK 277 to 373 s","h.npy",277,373),("RELOCK 434 to 530 s","h.npy",434,530),("RELOCK 816 to 1,000 s","h.npy",816,1000)): print(nm,"|",f(np.load(W+"/"+n,mmap_mode="r"),a,b))
