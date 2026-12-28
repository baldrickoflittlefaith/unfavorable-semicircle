#!/usr/bin/env python3
"""Are the passages round HARVEST's middle handshakes the same? python3 -I harvest_three.py HARVEST_8k_mono.s16 [T1 T2 ...]
For each pair, 0.5 s windows at equal distance from the handshake; best normalised correlation within +-20 ms, 60-3500 Hz. Prints every 2 s from -120 to +120 s, then the range over 0.3."""
import sys,numpy as np
R=8000; X=np.memmap(sys.argv[1],np.int16,"r"); T=[float(v) for v in sys.argv[2:]] or [3424.61,7957.6,10543.05]
def bp(x): F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); F[(f<60)|(f>3500)]=0; return np.fft.irfft(F,len(x))
def cc(p,q):   # p short, q longer
    r=np.correlate(q,p,"valid"); c=np.r_[0,np.cumsum(q*q)]; e=np.sqrt((c[len(p):]-c[:-len(p)])*(p@p)+1e-6); r=r/e; k=np.abs(r).argmax(); return r[k],k
def seg(t,d): i=int(t*R); return bp(np.asarray(X[max(0,i):i+int(d*R)],float))
base=seg(T[0],.45); lag=[0]
for t in T[1:]: r,k=cc(base,seg(t-.1,.65)); lag.append(k/R-.1); print("handshake at %.2f fits the first with r %.3f, shift %.5f s"%(t,r,lag[-1]))
T=[t+l for t,l in zip(T,lag)]; print("aligned starts",[round(t,4) for t in T])
P=[(a,b) for a in range(len(T)) for b in range(a+1,len(T))]
for a,b in P:
    o=np.arange(-120,120,.5); r=[cc(seg(T[a]+u,.5),seg(T[b]+u-.02,.54)) for u in o]; v=np.array([x[0] for x in r]); k=np.array([x[1]/R*1000-20 for x in r]); print("\npair %.1f / %.1f  |r| every 2 s (max of 4)"%(T[a],T[b])); print(" ".join("%d:%.2f"%(o[i],np.abs(v[i:i+4]).max()) for i in range(0,len(o),4))); g=np.abs(v)>.3; print("windows over 0.3:",int(g.sum()),"of",len(g),"offsets s",o[g][:60],"shift ms",k[g].round(2)[:12],"sign",np.sign(v[g])[:12])
