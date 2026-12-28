import sys;sys.path.insert(0,'/tmp/work/hunt/creator')
from lib import *; import numpy as np
v=by[16]; g=np.array([b['t']-a['t'] for a,b in zip(v,v[1:])],float); c=np.array([r['c'] for r in v[1:]]); p=np.array([r['c'] for r in v[:-1]])
for cap in(60,20,10):
    o=(c!='*')&(p!='*')&(g<cap); loc=np.array([np.median(g[max(0,i-50):i+50]) for i in range(len(g))]); x=g-loc
    mu=x[o].mean(); q=[(x,)]; M={k:(x[o&(c==k)].mean() if False else (g-loc)[o&(c==k)].mean()) for k in AL}; n=np.array([(o&(c==k)).sum() for k in AL]); w=np.array(list(M.values())); print(cap,'chi2',round((((w-mu)**2)*n/(g-loc)[o].var()).sum(),1),sorted([(round(float(b-mu),2),a) for a,b in M.items()])[:4],sorted([(round(float(b-mu),2),a) for a,b in M.items()])[-4:])
