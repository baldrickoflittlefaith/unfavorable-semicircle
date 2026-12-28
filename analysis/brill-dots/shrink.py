"""python3 -B shrink.py SIM.npz ... : how many levels the coder takes off a simulated dot, by its true distance from the background"""
import sys,numpy as np; from dots import *
for f in sys.argv[1:]:
    Y=load(f)[0]; Z=np.load(f); b=np.median(Y.reshape(len(Y),-1),1); v=np.repeat(np.arange(len(Y)),Z['n']); q=Z['place']; t=16+Z['rgb']@[.299,.587,.114]*219/255-b[v]; d=Y[v,q//50,q%50]-b[v]
    print(f.split('/')[-1],' '.join('%d to %d: %.1f'%(lo,hi,(np.sign(t)*(t-d))[k].mean()) for lo,hi in ((-60,-30),(-30,-15),(15,30),(30,60),(60,100),(100,150),(150,220)) if (k:=(t>=lo)&(t<hi)).sum()>20))
