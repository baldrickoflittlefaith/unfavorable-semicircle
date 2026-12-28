"""python3 -B tune.py SIM.npz ... : choose T and S on SIMULATED videos: share of the simulated dots found, false dots per video"""
import sys,numpy as np; from dots import *
for f in sys.argv[1:]:
    Y,_,_=load(f); Z=np.load(f); n=Z['n']; tv=np.repeat(np.arange(len(n)),n); true=np.unique(tv*2500+Z['place']); print(f.split('/')[-1],'true places per video',len(true)/len(n)); best=[]
    for t in (6,8,10,12,14,16,20,25,30):
        for s in (0,.1,.15,.2,.25,.3,.4):
            v,q,d,b=find(Y,t,s); k=v*2500+q; ok=np.isin(k,true); best.append(((~ok).sum()+len(true)-ok.sum(),t,s,ok.sum()/len(true),(~ok).sum()/len(n),ok.mean()))
    for x in sorted(best)[:6]: print('  T %d S %.2f found %.4f false per video %.4f right places %.4f'%x[1:])
