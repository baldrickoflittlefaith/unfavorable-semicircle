# env.py: needs g.i16. Does the loudness-by-second follow GOLDEN's picture read as bytes? Nine byte orders, 25 to 400 bytes a second, any starting point.
import numpy as np
x=np.memmap("g.i16","<i2","r"); S=44100
n=len(x)//S; a=np.array([x[i*S:(i+1)*S].mean() for i in range(n)])/64.; sd=np.array([x[i*S:(i+1)*S].std() for i in range(n)])/64.
np.save("env.npy",np.stack([a,sd]))
img=np.fromfile("../../../viewer/composites/one-offs/golden.rgb",np.uint8).reshape(769,769,3).astype(float)
def blocks(seq,R):   # mean and sd of R bytes per second
    m=int(len(seq)/R); e=(np.arange(m+1)*R).round().astype(int)
    c=np.r_[0,np.cumsum(seq)]; c2=np.r_[0,np.cumsum(seq**2)]; k=np.diff(e)
    mu=(c[e[1:]]-c[e[:-1]])/k; return mu, np.sqrt(np.maximum((c2[e[1:]]-c2[e[:-1]])/k-mu**2,0))
def best(a,b):  # best normalised correlation of template b (shorter) inside a, or the other way
    if len(b)>len(a): a,b=b,a
    m=len(b); bz=b-b.mean(); N=1<<int(np.ceil(np.log2(len(a)+m)))
    cc=np.fft.irfft(np.fft.rfft(a,N)*np.conj(np.fft.rfft(bz,N)),N)[:len(a)-m+1]
    c=np.r_[0,np.cumsum(a)]; c2=np.r_[0,np.cumsum(a*a)]; v=c2[m:]-c2[:-m]-(c[m:]-c[:-m])**2/m
    r=cc/np.sqrt(np.maximum(v,1e-9)*(bz**2).sum()); k=int(np.argmax(np.abs(r))); return float(r[k]),k
orders={"rgb":img.reshape(-1),"bottom-up bgr (BMP)":img[::-1,:,::-1].reshape(-1),"bottom-up rgb":img[::-1].reshape(-1),"columns rgb":img.transpose(1,0,2).reshape(-1),
 "planes":img.transpose(2,0,1).reshape(-1),"grey":img.mean(2).reshape(-1),"r":img[:,:,0].reshape(-1),"g":img[:,:,1].reshape(-1),"b":img[:,:,2].reshape(-1)}
A=a[:]
for name,seq in orders.items():
    res=[]
    for k,R in enumerate(np.arange(25,400.01,.25)):
        if len(seq)/R<600: break
        mu,s=blocks(seq,R); res.append((abs(best(A,mu)[0]),float(R),best(A,mu)))
    res.sort(reverse=True); print(name,[(round(c,3),R,b[1]) for c,R,b in res[:4]])
