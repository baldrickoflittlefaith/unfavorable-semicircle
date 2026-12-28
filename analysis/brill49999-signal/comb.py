import numpy as np
S=__import__("os").environ["B49999"]+"/"; a=np.memmap(S+"a.f32","<f4").reshape(-1,2)[:,1]; sr=44100; D=10; N=1<<20
f=np.fft.rfftfreq(N,1/sr); n=np.arange(6,120.5,.5); H=np.arange(1,13)
import collections; hit=collections.defaultdict(list); w=np.hanning(D*sr)
for T in range(0,1320,5):
    x=np.array(a[T*sr:(T+D)*sr],float)
    if len(x)<D*sr: break
    P=np.abs(np.fft.rfft((x-x.mean())*w,N))**2; m=np.array([np.median(P[max(0,i-400):i+400]) for i in range(0,80000,200)]); R=P[:80000]/np.repeat(m,200)
    def comb(base):
        F=base/n[:,None]*H[None]; F=F[:,:]; i=np.round(F/f[1]).astype(int); ok=(F<1800)&(F>30); v=np.maximum.reduce([R[np.clip(i+d,0,79999)] for d in range(-2,3)]); return np.array([np.exp(np.log(v[k][ok[k]]).mean()) if ok[k].sum()>=3 else 0 for k in range(len(n))])
    q=comb(2500.); c=[comb(2500.*e) for e in (.9863,1.0137)]; b=comb(2400.); cb=max(z.max() for z in c)
    for k in np.argsort(-q)[:3]:
        if q[k]>2*cb and q[k]>15: hit["A n=%.1f"%n[k]].append((T,int(q[k])))
    for k in np.argsort(-b)[:3]:
        if b[k]>2*cb and b[k]>15: hit["B n=%.1f"%n[k]].append((T,int(b[k])))
for k,v in sorted(hit.items(),key=lambda z:-len(z[1])): print(k,len(v),v[:14])
