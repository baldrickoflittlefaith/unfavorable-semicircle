from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,numpy as np;sys.path.insert(0,PROJECT + "/analysis/signals/part2")
from declip import *
t,x=get(sys.argv[1],8)
F=70.1*1.628**np.arange(-3,5); P=dict(km=.015,lam=.1)
for rnd in range(4):
    s,p,u,K,_=fit(t,x,F,**P); n=len(F); a=s[:n*K].reshape(n,K); b=s[n*K:].reshape(n,K); c=a-1j*b; T=np.arange(K)*P["km"]
    print("round",rnd,"held %.4f fit %.4f"%held(t,x,F,**P),F.round(2))
    G=F.copy()
    for k in range(n):
        A=np.abs(c[k]); w=A*A; d=(c[k][1:]*np.conj(c[k][:-1])); df=np.angle(d.sum())/(2*np.pi*P["km"]); print("  %.2f df %+.2f coherence %.2f"%(F[k],df,abs(c[k].sum())/A.sum()), " ".join("%2d"%round(10*v) for v in A)); print("        phase"," ".join("%4d"%round(np.degrees(np.angle(v))) if abs(v)>.3 else "   ." for v in c[k])); G[k]+=df*.7
    F=G
