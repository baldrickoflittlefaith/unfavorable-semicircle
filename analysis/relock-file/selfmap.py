"""Which passages of the restored sound return? Short pieces, because the sound has slips. python -B selfmap.py [FIRST_SECOND] > selfmap.txt"""
from lib import *
import sys
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.fft import rfft,irfft
y=np.load(W+"/y.npy"); Q=SR//10; hp=butter(4,[100,1300],"band",fs=Q,output="sos"); z=np.stack([sosfiltfilt(hp,resample_poly(y[:,c].astype("f4"),1,10)) for c in (0,1)],1).astype("f4"); np.save(W+"/z.npy",z)
n=int(.08*Q); N=2**23; Z=[rfft(z[:,c],N) for c in (0,1)]; E=[]
for c in (0,1): cs=np.r_[0,np.cumsum(z[:,c].astype(float)**2)]; E.append(np.sqrt(np.maximum(cs[n:]-cs[:-n],1e-3*n*np.median(z[:,c]**2))).astype("f4"))
def lay(x):
    r=0
    for c in (0,1): v=x[:,c]-x[:,c].mean(); r=r+irfft(Z[c]*np.conj(rfft(v,N)),N)[:len(E[c])]/E[c]/np.sqrt((v**2).sum())/2
    return r
if __name__=="__main__":
    out=[]
    for k,a in enumerate(range(int(float(sys.argv[1])*Q) if len(sys.argv)>1 else 0,len(z)-n,Q//2)):
        x=z[a:a+n]; r=lay(x); lo=max(0,a-Q//2); r[lo:a+Q//2]=0; i=int(r.argmax()); b=0
        if k%4==0: b=float(lay(x[::-1]).max())
        out.append((a/Q,i/Q,float(r[i]),b)); 
        if r[i]>.6: print("%8.2f -> %8.2f  distance %9.3f  likeness %.2f"%(a/Q,i/Q,(i-a)/Q,r[i]),flush=True)
    o=np.array(out); np.save(W+"/selfmap%s.npy"%(sys.argv[1] if len(sys.argv)>1 else ""),o); print("pieces",len(o),"over 0.6:",(o[:,2]>.6).sum(),"| backwards",(o[::4,3]>0).sum(),"over 0.6:",(o[:,3]>.6).sum(),"best %.2f"%o[:,3].max())
