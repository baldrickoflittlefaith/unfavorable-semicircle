"""The fixed start of a Windows program (public, the same in all), sought on each side of the sound, one byte a value. python -B dos.py [other_h.npy]"""
from lib import *
import sys
from scipy.signal import butter,sosfiltfilt
from scipy.fft import rfft,irfft
SENT=b"This program cannot be run in DOS mode.\r\r\n$"; CODE=bytes.fromhex("0e1fba0e00b409cd21b8014ccd21")
FULL=bytes.fromhex("4d5a90000300000004000000ffff0000b8000000000000004000000000000000")+b"\0"*28+bytes.fromhex("f8000000")+CODE+SENT+b"\0"*7
h=np.load(sys.argv[1] if len(sys.argv)>1 else W+"/h.npy",mmap_mode="r"); Q=8; n=int(len(h)/SR*2773*Q); N=2**int(np.ceil(np.log2(n+4096)))
g=[np.interp(np.arange(n)*(SR/2773/Q),np.arange(len(h)),h[:,c]).astype("f4") for c in (0,1)]; FG=[rfft(x,N) for x in g]; E=[np.r_[0,np.cumsum(x.astype(float)**2)] for x in g]; rng=np.random.default_rng(1)
def lay(b,c,back,sg):
    b=np.frombuffer(b,"u1").astype(float); b=b-128 if not sg else np.where(b>127,b-256,b); t=b[::-1] if back else b; m=len(t); u=np.r_[np.full(40,t[0]),t,np.full(40,t[-1])]; w=np.interp(np.arange(len(u)*Q)/Q,np.arange(len(u)),u); w=sosfiltfilt(butter(4,[50/2773,1250/2773],"band",fs=Q,output="sos"),w)[40*Q:(40+m)*Q]
    e=E[c][m*Q:n]-E[c][:n-m*Q]; return irfft(FG[c]*np.conj(rfft(w.astype("f4"),N)),N)[:len(e)]/np.sqrt(np.maximum(e,.002*np.median(e))*(w**2).sum())
for nm,b in (("code and sentence, 57 bytes",CODE+SENT),("whole start, 128 bytes",FULL)):
    for c in (0,1):
        for back in (0,1):
            for sg in (0,1):
                r=lay(b,c,back,sg); top=[]
                for _ in range(4): i=int(r.argmax()); top.append("%.2f at %.2f s"%(r[i],i/Q/2773)); r[max(0,i-200*Q):i+200*Q]=-1
                print(nm,"|","left right".split()[c],"|",("forwards","backwards")[back],"|",("plain","signed")[sg],"|",", ".join(top),flush=True)
