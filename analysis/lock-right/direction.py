"""G of CHECKS.txt: which way does the right channel run?  python3 -I -B analysis/lock-right/direction.py LOCK.f32 DOOM3.exe > analysis/lock-right/direction.txt
A sharp start: the sound's step size over the next 4 old samples is at least 6 times that over the 4 before, which are quiet. Counted by place within a 40-sample part."""
import sys, io, numpy as np, soundfile as sf
from scipy.signal import lfilter
B=11815.4; P=B/160; x=np.fromfile(sys.argv[1],"<f4").reshape(-1,2)[:,1].astype(float); c=np.concatenate([[0],np.cumsum(x)]); e=15*P+np.arange(int((len(x)-20*P)/P))*P; v=np.diff(np.interp(e,np.arange(len(c)),c))/P
def held(v):
    u=v.copy(); u[1:]-=.9535*v[:-1]; n=len(u)//160; b=u[:n*160].reshape(n,160); out=[]; i=140
    while i<n-3:                                                                       # one average per held pattern of 4 blocks or more
        j=i+1
        while j<n and np.abs(b[j]-b[i]).mean()<.03+.1*np.abs(b[i]).mean(): j+=1
        if j-i>=4 and np.abs(b[i]).mean()>.003: out.append(b[i+1:j-1].mean(0))
        i=j
    return np.array(out)
def starts(h):
    h=np.abs(np.concatenate([h,h[:,:12]],1)); n=np.zeros(40,int)
    for r in h:
        for k in range(4,160):
            a=r[k-4:k].mean(); z=r[k:k+4].mean()
            if z>.03 and z>6*a and r[k]>3*a: n[k%40]+=1
    return n
h=held(v); print(len(h),"held patterns in LOCK")
def show(name,h):
    for w,q in (("as heard",h),("reversed",h[:,::-1])): n=starts(q); t=np.array([sum(n[(k+i)%40] for i in range(8)) for k in range(40)]); print(f"{name}, {w}: sharp starts {n.sum()}; most in any 8 of 40 places {t.max()} (from place {t.argmax()}), even spread {n.sum()/5:.0f};",n.tolist())
show("LOCK",h)
b=open(sys.argv[2],"rb").read(); b=b[:len(b)//33*33]; d=sf.read(io.BytesIO(b),format="RAW",subtype="GSM610",samplerate=8000,channels=1,dtype="float64")[0]; g=np.flatnonzero(np.frombuffer(b,np.uint8)[::33]>>4==13)[::40]
q=np.array([lfilter([1,-1],[1,-.9535],np.tile(d[k*160:k*160+160],3))[160:320] for k in g]); s=np.array([np.diff(d[k*160:k*160+160],prepend=d[k*160+159]) for k in g]); show("DOOM3.exe decoded, forwards",s)
