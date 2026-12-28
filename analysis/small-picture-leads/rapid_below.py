"""Exploratory: the step between rows below row 22 of RAPID's bar.  python -B rapid_below.py > rapid_below.txt"""
import numpy as np
from rapid_phase import phase,R
rng=np.random.default_rng(2)
def st(B):
    o={}
    for s in range(-60,61):
        a,b=(B[1:,:76-s],B[:-1,s:]) if s>=0 else (B[1:,-s:],B[:-1,:76+s]); a=a-a.mean(1,keepdims=True); b=b-b.mean(1,keepdims=True); o[s]=(a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum())
    return o
for a in range(0,420,23):
    B=R[a:a+23,:76]; o=st(B); k=sorted(o,key=o.get,reverse=True)[:4]; l=np.quantile([max(st(B[rng.permutation(len(B))]).values()) for _ in range(300)],.99); p=[phase(R[r,:76]) for r in range(a,min(a+23,420))]; u=[(r,x[0]) for r,x in enumerate(p) if x[1]>=1.3 and x[2]>15]
    print("rows %d to %d: best moves"%(a,a+22),[(s,round(float(o[s]),2)) for s in k],"99%% of orders %.2f"%l,"| rows with a phase %d, fitting a fall of 0, 1, 2 a row:"%len(u),[max([sum((p0-j*r)%3==x for r,x in u) for p0 in range(3)]) for j in range(3)])
