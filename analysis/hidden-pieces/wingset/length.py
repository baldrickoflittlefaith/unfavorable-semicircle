"""length.py NAME... : the length of the pieces and whether it is constant (CHECKS.txt, LENGTH)."""
import sys,numpy as np; from run import S; from sounds import read
from foldp import curves,prof,agree
for n,f,ch,sr in S:
    if n not in sys.argv[1:]: continue
    x=read(f,0,600,ch,sr)[0].astype(float); C=curves(x,sr); k=sr/44100; c=max(C,key=lambda c:agree(prof(C[c],1853*k,16))); v=C[c]
    p=prof(v,1853*k,16,48,8); p=p-p.mean(1,keepdims=True); G=np.fft.rfft(p,axis=1); m=G.mean(0); g=np.arange(-.5,.5,.001)
    def place(q,m): return g[(np.exp(2j*np.pi*g[:,None]*np.arange(len(m)))*(np.conj(q)*m)).real.sum(1).argmax()]
    s=np.array([place(q,m) for q in G]); like=[np.corrcoef(a,p.mean(0))[0,1] for a in p]; t=(np.arange(8)+.5)*len(x)/8/k; a,b=np.polyfit(t,s,1); r=s-a*t-b; e=np.sqrt((r**2).sum()/6/((t-t.mean())**2).sum())
    print("%-22s curve %-10s places in pieces: %s | likeness %s | length %.3f +- %.3f, scatter %.1f%% of a piece"%(n,c," ".join("%+.3f"%q for q in s)," ".join("%.2f"%q for q in like),1853+a*1853**2,e*1853**2,100*np.sqrt((r**2).sum()/6)))
