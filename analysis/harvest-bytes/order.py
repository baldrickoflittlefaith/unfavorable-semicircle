"""Byte order, and the 200 Hz tone of the middle in the numbers read. python order.py > order.txt (WORK)"""
from vox import *
for nm,R in (("first recording",range(600,12000,40)),("middle",range(12600,21600,40)),("second recording",range(24600,33800,40))):
    B=A=N=0
    for t in R:
        y=np.array(P5[t*5000-(t>24490):][:200000],float); lo=y<-14000; pk=(abs(y-6500)<900)&np.roll(lo,-1); i=np.flatnonzero(pk[16:-16])+16; i=i[(i%4)==0]     # 7F: points 4,5 or 8,9 of a frame
        other=lambda j: pk[j]                                  # the other channel's high byte is 4 points away
        quiet=(np.abs(y[i-4])<13000)&(np.abs(y[i+4])<13000)&~pk[i-4]&~pk[i+4]; i=i[quiet]; b=lo[i-2]&lo[i-1]; a=lo[i+2]&lo[i+3]; B+=b.sum(); A+=a.sum(); N+=len(i)
    print("%s: %d lone peaks with the other channel away from its limits; two floor points before %.3f, after %.3f"%(nm,N,B/N,A/N))
num=np.load("num.npy",mmap_mode="r"); ok=np.repeat(np.load("err.npy")[:,0]<1.5,625)
for a,b in ((180,300),(20,140),(370,470)):
    x=np.array(num[a*44100:b*44100],float)*ok[a*44100:b*44100][:,None]; n=88200
    for k in (0,1): S=(abs(np.fft.rfft(x[:len(x)//n*n,k].reshape(-1,n)*np.hanning(n),axis=1))**2).mean(0); f=lambda h: S[int(2*h)]/np.median(S[int(2*h)-60:int(2*h)+60]); print("%d to %d s at original speed, channel %d: power at 200 Hz over its surroundings %.0f times, 400 Hz %.0f, 600 Hz %.0f; at 230 Hz %.1f"%(a,b,k+1,f(200),f(400),f(600),f(230)))
