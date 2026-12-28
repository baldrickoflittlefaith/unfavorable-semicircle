#!/usr/bin/env python3
"""Season 12 clips: which share a recording, and when are the knocks? python3 -I s12_overlap.py noise.pkl
Normalised cross-correlation of every pair at 4 kHz (60-1800 Hz), at least 1 s overlap, normalised over the overlap; then knock times (level jumps >12 dB in 20 ms)."""
import sys,pickle,numpy as np
d=pickle.load(open(sys.argv[1],"rb")); L=[(k[:6],o) for k,o in d.items() if 12 in o["seasons"] or (26 in o["seasons"] and "thump" in o["label"])]
def dec(x,sr):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);F[(f<60)|(f>1800)]=0;m=int(len(x)*4000/sr);return np.fft.irfft(F[:m//2+1],m)*m/len(x)
X=[dec(o["a"][:,0].astype(float),o["sr"])[:40000] for k,o in L]; N=1<<17; res=[]
for i in range(len(X)):
    for j in range(i):
        a,b=X[i],X[j]; r=np.fft.irfft(np.fft.rfft(a,N)*np.conj(np.fft.rfft(b,N)),N); ca,cb=np.concatenate([[0],np.cumsum(a*a)]),np.concatenate([[0],np.cumsum(b*b)])
        lag=np.arange(-len(b)+4000,len(a)-4000); s0=np.maximum(0,lag);e0=np.minimum(len(a),lag+len(b)); ea=ca[e0]-ca[s0]; eb=cb[e0-lag]-cb[s0-lag]
        q=np.abs(r[lag%N])/np.sqrt(ea*eb+1e-3*ca[-1]*cb[-1]); k=int(q.argmax()); res.append((float(q[k]),L[i][0],L[j][0],round(lag[k]/4000,4),round(float((e0-s0)[k]/4000),2)))
res.sort(reverse=True); print("pairs",len(res),"median",round(np.median([r[0] for r in res]),3)); [print("%.3f %s starts %s's sound; lag %.4f s, overlap %.2f s"%(r[0],r[1],r[2],r[3],r[4])) for r in res[:16]]
for (k,o),x in zip(L,X):
    e=10*np.log10((x[:len(x)//80*80].reshape(-1,80)**2).mean(1)+1e-9); j=[i for i in range(2,len(e)) if e[i]-e[i-2]>12 and e[i]>e.max()-25]; t=[j[0]] if j else []
    for i in j:
        if i-t[-1]>7: t.append(i)
    print(k,"x%d"%o["count"],len(t),"knocks",[round(i*.02,2) for i in t],"gaps",np.diff(t).__mul__(.02).round(2).tolist())
