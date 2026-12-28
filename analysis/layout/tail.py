"""python3 -I tail.py tab.npz : width scan on the clean stretches, and local lag limits"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layout import *
T=load(sys.argv[1])
for s,a,b,m,q in ((16,2450,7507,.3,.03),(16,5400,7507,.3,.03),(17,2600,5367,.05,.03),(7,3000,7382,.3,.15)):
    x=T['rgb'][T['season']==s].astype(float)[a:b]; v=((x-x.mean(0))**2).sum(1).mean()/2; n=len(x); R=[]
    for W in range(94,113):
        g,g0,c=align(x,W,min(1500,60*(n//80)),q=q,s2=v*m); R.append((W,c[0],c[-1],g[-1]))
    f=min(r[1] for r in R);h=min(r[2] for r in R); print('season',s,a,b,'\n  W:fwd excess/refined excess/lost ',' '.join('%d:%d/%d/%d'%(r[0],r[1]-f,r[2]-h,r[3]) for r in R),flush=True)
    y=x-np.stack([np.convolve(np.pad(x[:,c],200,'edge'),np.ones(401)/401,'valid') for c in range(3)],1); L=np.arange(70,125); w=np.ones(200)/200
    D=np.stack([np.convolve(((y[l:]-y[:-l])**2).sum(1)[:n-125],w,'valid') for l in L]); l=L[D.argmin(0)]; con=1-D.min(0)/np.median(D,0); k=con>np.median(con)*.7
    u,c=np.unique(l[k],return_counts=True); print('  local best lag (windows of 200, clear ones): share',dict(zip(u.tolist(),np.round(c/c.sum(),2).tolist())))
