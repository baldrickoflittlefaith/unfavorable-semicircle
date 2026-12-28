"""The cube of cube.py for every shape: 48 ways, the best three tuned."""
import sys; sys.path.insert(0,"analysis/point-order")
from cube import *
for n in MAIN:
    Q=load(n)@frame(n).T; P=Q[np.linspace(0,len(Q)-1,min(60000,len(Q))).astype(int)]; I=pairs(len(P)); lo,hi=np.percentile(P,[.02,99.98],0); c=(lo+hi)/2; R=[]
    for q in (1.,1.1): R+=[(bad(key(P,c,(hi-lo).max()*q,fl,o,8),I),fl,o) for fl,o in W48]
    R.sort(); seen=[]
    for v,fl,o in R:
        if (fl,o) not in seen: seen.append((fl,o))
    T=sorted((fit(P,fl,o,I,0,n=300)[:3]+(nm(fl,o),) for fl,o in seen[:3]),key=lambda x:x[0]); b,c,s,w=T[0]; print("%-20s cube %.4f %s side %.1f ratio %.3f"%(n,b,w,s,s/(hi-lo).max()),flush=True)
