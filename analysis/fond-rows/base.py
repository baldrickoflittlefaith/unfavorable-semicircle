"Shared by the scripts here: the picture, its hue, the bands' hue at each place, and the column split of analysis/woven-halves/pull.py"
import numpy as np
import os; SPLIT=[l.strip() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../woven-halves/pull.txt")) if len(l.strip())==200 and set(l.strip())=={"A","b"}][0]
A=np.array([c=="A" for c in SPLIT])
def load(p):
    F=np.load(p)["FOND"].astype(float); f=np.where(F<=2,0,F); m=f.max(2); n=f/np.maximum(m,1)[...,None]; xs=np.where(A)[0]
    h=np.stack([np.median(n[:,xs[np.argsort(abs(xs-x),kind="stable")[:11]]],1) for x in range(200)],1)
    return F,m,n,h,(np.abs(n-h).max(2)<.15)
