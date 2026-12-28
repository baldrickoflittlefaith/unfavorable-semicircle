"""Plateaus: stretches in which the returned passage keeps one distance to its first copy. python -B plateaus.py OUT.npy "((FROM,TO,DISTANCE),)" """
from lib import *
import sys
h=np.load(W+"/h.npy",mmap_mode="r"); wl=int(.02*SR); M=3000; res=[]
for a0,a1,D in eval(sys.argv[2]):
    Dn=int(D*SR); prev=None; st=None
    for a in range(int(a0*SR),int(a1*SR),wl//2):
        x=np.array(h[a:a+wl]); s=np.array(h[a+Dn-M:a+Dn+wl+M]); r=0; N=2**14
        for c in (0,1): F=np.fft.irfft(np.fft.rfft(s[:,c],N)*np.conj(np.fft.rfft(x[:,c],N)))[:2*M+1]; cs=np.r_[0,np.cumsum(s[:,c].astype(float)**2)]; r=r+F/np.sqrt((cs[wl:wl+2*M+1]-cs[:2*M+1])*(x[:,c]**2).sum())/2
        i=int(r.argmax()); ok=r[i]>.75
        if ok and prev is not None and abs(i-prev)<=2: end=a+wl
        elif ok:
            if st is not None: res.append((st,end,lag))
            st=a; end=a+wl; lag=i-M+Dn
        else:
            if st is not None: res.append((st,end,lag))
            st=None
        prev=i if ok else None
r=np.array([q for q in res if q[1]-q[0]>=.045*SR]); np.save(W+"/"+sys.argv[1],r); d=(r[:,1]-r[:,0])/SR*1000
print(len(r),"plateaus of 45 ms or more; lengths",np.round(np.percentile(d,[5,25,50,75,95,100])).tolist()); b=r[:,0]; print("steps between starts ms",np.round(np.diff(b)[:60]/44.1).astype(int).tolist())
