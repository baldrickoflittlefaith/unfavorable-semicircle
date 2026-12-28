"""Step 3: places where the sound, laid out in rows, has neighbouring rows alike. python -B pictures.py > pictures.txt"""
import sys,glob; from lib import *
from scipy.signal import butter,sosfiltfilt
from scipy.fft import rfft,irfft
WIN,HOP,LO,HI=16384,8192,8,1100; rng=np.random.default_rng(5)
def test(v):
    o=[]
    for s in range(0,len(v)-WIN,HOP):
        x=v[s:s+WIN]; 
        if x.std()<1e-4: o.append((s,0,0,0,0,0)); continue
        x=x/np.sqrt(np.convolve(x**2,np.ones(257)/257,"same")+.05*x.var()); x=x-x.mean(); r=irfft(np.abs(rfft(x,2*WIN))**2)[:4*HI+4]; r=r/r[0]*WIN/(WIN-np.arange(len(r))); q=r[LO:HI+1]; w=int(q.argmax())+LO
        k=np.arange(LO,HI+1); f=k/w; g=w/k; tol=min(max(16,.05*w),w/4)+1; other=np.where(k>=w,np.abs(f-np.round(f))*w>tol,(np.abs(g-np.round(g))*k>np.minimum(tol,k/4))&(k>16*(w>64))); o.append((s,w,r[w],(q[other].max() if other.any() else 0),r[2*w],r[4*w]))
    return np.array(o)
def ok(o,top): return (o[:,2]>=.4)&(o[:,2]>=2*o[:,3])&(o[:,4]<o[:,2])&(o[:,4]>o[:,5])&(o[:,2]>top)
def shuffled(v): b=v[:len(v)//64*64].reshape(-1,64); return b[rng.permutation(len(b))].ravel()
h=np.load(W+"/h.npy",mmap_mode="r"); T=SR/2773.; n=int(len(h)/T)-2; V={}
for c in (0,1): V["RELOCK "+"LR"[c]]=(2773.,np.interp(np.arange(n)*T,np.arange(len(h)),h[:,c]))
a,b=V["RELOCK L"][1],V["RELOCK R"][1]; V["RELOCK, left and right in turn"]=(5546.,np.stack([a,b],1).ravel())
f=glob.glob("../../one-offs/first-channel/*LOCK-P5*"); f=[q for q in f if "DELOCK" not in q and "RELOCK" not in q][0]
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-t","700","-map","0:a:0","-ac","2","-ar","48000","-f","f32le","-"],capture_output=True,check=True).stdout,"<f4").reshape(-1,2)[:,0]; x=x[58:]; m=len(x)//32; u=x[:m*32].reshape(m,32).mean(1); u=sosfiltfilt(butter(3,20,"high",fs=1500,output="sos"),u); V["LOCK L, first 700 s (control)"]=(1500.,u)
q=np.load(W+"/ctl-icon_h.npy"); n=int(len(q)/T)-2; q=np.stack([np.interp(np.arange(n)*T,np.arange(len(q)),q[:,c]) for c in (0,1)],1)
V["Hearthstone sent through RELOCK's chain, L (control)"]=(2773.,q[:,0]); V["the same, left and right in turn"]=(5546.,q.ravel())
np.savez(W+"/V.npz",**{k.replace(" ","_"):v[1].astype("f4") for k,v in V.items()})
for nm,(rate,v) in V.items():
    s=test(shuffled(v)); top=s[:,2].max(); o=test(v); p=o[ok(o,top)]; loose=o[(o[:,2]>=.4)]
    print("%s: windows %d, shuffled highest %.2f, passing %d, at 0.4 or more without the other marks %d"%(nm,len(o),top,len(p),len(loose)))
    for q in p: print("   from %.1f s: rows of %d values, likeness %.2f, 2 rows %.2f, 4 rows %.2f, next other row length %.2f"%(q[0]/rate,q[1],q[2],q[4],q[5],q[3]))
    for q in loose:
        if not any((p[:,0]==q[0])) if len(p) else True: print("   not passed, %.1f s: rows of %d, %.2f, 2 rows %.2f, 4 rows %.2f, other %.2f"%(q[0]/rate,q[1],q[2],q[4],q[5],q[3]))
