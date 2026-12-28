"""Common parts: reading, the filter H, restoring. Every program limits itself to 2.9 GB."""
import numpy as np, subprocess, glob, pathlib, sys, os, resource, pickle
if not os.environ.get("NOLIMIT"): resource.setrlimit(resource.RLIMIT_AS,(2900<<20,2900<<20))
from scipy import fft as sf; from scipy.signal import resample_poly, butter, sosfiltfilt
H_=pathlib.Path(__file__).resolve().parent; P=H_.parents[1]; W=pathlib.Path(os.environ.get("WORK",P/"work/sn-restored")); W.mkdir(parents=True,exist_ok=True)
SR=44100; FS=5512.5; BRO=[0,1,4,5,16,13,15,2,32,45,48]; EIGHT=[0,1,4,5,15,2,45,48]
def path(k):
    k=str(k)
    if k=="RATE": return str(P/"one-offs/stabilitory-newing/RATE.webm")
    if k.startswith("BE"): return str(P/f"stabilitory-newing-BELT/⊕BELT {k[2:]}.mp4")
    return glob.glob(str(P/f"stabilitory-newing-BROTHER/⊕ BROTHER {k}-*.webm"))[0]
def decode(f,sr=SR): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:a:0","-ac","2","-ar",str(sr),"-f","f32le","-"],stdin=subprocess.DEVNULL,capture_output=True,check=True).stdout,"<f4").reshape(-1,2).T
def low(k):
    """both sides at 5,512.5 a second, kept in WORK"""
    p=W/f"low-{k}.npy"
    if not p.exists():
        x=decode(path(k)); np.save(p,np.stack([resample_poly(c.astype(np.float32),1,8) for c in x]).astype(np.float32))
    return np.load(p)
def gain(name="H.npz"): z=np.load(W/name); return z["f"],z["g"]
def shape(x,fun,fs=FS):
    """x through a real gain fun(f)"""
    n=sf.next_fast_len(len(x)+4096,real=True); X=sf.rfft(x-x.mean(),n); return sf.irfft(X*fun(np.fft.rfftfreq(n,1/fs)).astype(np.float32),n)[:len(x)].astype(np.float32)
def restore(x,name="H.npz",fs=FS,lim=25,lo=40,hi=2300):
    f,g=gain(name); return shape(x,lambda q:np.where((q>lo)&(q<hi),1/np.maximum(np.interp(q,f,g),10**(-lim/20)),0),fs)
def smooth(a,b):
    o=[]; p=1
    while p<=b:
        q=p
        while q<=b:
            r=q
            while r<=b:
                t=r
                while t<=b:
                    u=t
                    while u<=b:
                        if u>=a: o.append(u)
                        u*=2
                    t*=3
                r*=5
            q*=7
        p*=11
    return np.array(sorted(o))
def lengths(n,ratio):
    "N >= n and M, both easy to transform, M/N = ratio to 0.002%"
    A=smooth(n,int(n*1.12)); A=A[A%2==0]; B=smooth(int(n*ratio*.99),int(n*ratio*1.13)); B=B[B%2==0]; w=A*ratio; j=np.clip(np.searchsorted(B,w),1,len(B)-1); j=np.where(abs(B[j-1]-w)<abs(B[j]-w),j-1,j); e=abs(B[j]/w-1); g=np.flatnonzero(e<2e-5); i=g[0] if len(g) else int(e.argmin()); return int(A[i]),int(B[j[i]]),float(e[i])
