"""loyal20d.py REPO WORK TUNES : first look at what LOYAL has beside the song: agreement by pitch, and echoes of the song within 25 s"""
import sys,numpy as np
exec(open(__file__.replace('20d','20b')).read().split("print('sides of LOYAL")[0])
from scipy.signal import coherence,welch
y=fast(L)[:,0]; X=pv.sum(1); k,s=lag(y,X); n=min(len(X),len(y)-k); a=y[k:k+n]; b=X[:n]
f,C=coherence(a,b,r,nperseg=2048); _,Pa=welch(a,r,nperseg=2048); _,Pb=welch(b,r,nperseg=2048)
for lo,hi in((20,100),(100,200),(200,400),(400,800),(800,1500),(1500,3000),(3000,6000),(6000,10000)):
    m=(f>=lo)&(f<hi); print('%5d-%5d Hz: agreement (coherence) %.2f | share of power LOYAL %.3f, song %.3f'%(lo,hi,C[m].mean(),Pa[m].sum()/Pa.sum(),Pb[m].sum()/Pb.sum()))
Y=fast(L)[:,0]; N=2**21; F=np.fft.rfft(Y,N); G=np.fft.rfft(X,N); c=F*np.conj(G); c=np.fft.irfft(c/(np.abs(G)**2+np.median(np.abs(G)**2)),N); c=np.abs(np.roll(c,N//2-k)); o=[]; q=c.copy()
for _ in range(10): j=int(q.argmax()); o.append((round((j-N//2)/r*1000,2),round(q[j]/c.max(),3))); q[max(0,j-40):j+40]=0
print('copies of the song, ms from the main one and strength:',o,'| usual',round(np.median(c)/c.max(),4))
