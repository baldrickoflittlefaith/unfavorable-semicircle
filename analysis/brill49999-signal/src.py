# joins the three copies of the first 151 s (one forwards, two backwards) into one wave at 44,100
import numpy as np
from scipy import signal
S=__import__("os").environ["B49999"]+"/"; a=np.memmap(S+"a.f32","<f4").reshape(-1,2)[:,1]; sr=44100
def piece(C,t0,t1): # source time t -> C-t, exact to the sample, then shifted by a fraction
    i0=int(t0*sr); n=int((t1-t0)*sr); c=C*sr; j=int(np.floor(c))-i0-np.arange(n); return np.array(a[j],float), c-np.floor(c)
def frac(y,x):
    X=np.fft.rfft(x); Y=np.fft.rfft(y); f=np.arange(len(X))/len(x); b=(f*sr>100)&(f*sr<2000); C=Y[b]*X[b].conj(); d=np.linspace(-1.5,1.5,301); q=[np.abs((C*np.exp(2j*np.pi*f[b]*e)).sum().real) for e in d]; return d[int(np.argmax(q))]
N=int(151*sr); F=np.array(a[:N],float); num=F.copy(); den=np.ones(N); V=(F[int(101*sr):int(108*sr)]*0)
num[int(101*sr):int(108*sr)]=0; den[int(101*sr):int(108*sr)]=0
for C,t0,t1 in ((831.74562,.3,42),(1191.28791,1.5,150.5)):
    y,_=piece(C,t0,t1); x=F[int(t0*sr):int(t0*sr)+len(y)]
    fs=[]; g=[]
    for s in range(0,len(y)-10*sr,10*sr):
        u,v=y[s:s+10*sr],x[s:s+10*sr]; e=frac(u-u.mean(),v-v.mean()); fs.append(round(float(e),2)); g.append(round(float(np.corrcoef(u,v)[0,1]),3)); 
    print(C,"shift in samples per 10 s",fs,"likeness",g)
    e=float(np.median(fs)); f=np.fft.rfftfreq(len(y)); y=np.fft.irfft(np.fft.rfft(y)*np.exp(2j*np.pi*f*e),len(y)); k=signal.correlate(x[:sr*20]-x[:sr*20].mean(),y[:sr*20]-y[:sr*20].mean(),"same",method="fft"); print(" after: lag",k.argmax()-sr*10)
    s=int(t0*sr); num[s:s+len(y)]+=y; den[s:s+len(y)]+=1
src=np.where(den>0,num/np.maximum(den,1),0); np.save(S+"src.npy",src.astype("f4")); np.save(S+"den.npy",den.astype("i1")); print(np.bincount(den.astype(int)))
