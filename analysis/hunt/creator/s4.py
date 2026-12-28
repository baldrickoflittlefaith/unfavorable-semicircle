# same picture in two seasons? align colours at every offset
import sys;sys.path.insert(0,'/tmp/work/hunt/creator')
from lib import *
import numpy as np
X={s:np.array([[int(r[k] or 0) for k in 'rgb'] for r in v],float) for s,v in by.items()}
def norm(a): a=a-a.mean(0); return a/ (a.std()+1e-9)
for i,s in enumerate(X):
    for t in list(X)[i+1:]:
        a,b=norm(X[s]),norm(X[t]); n,m=len(a),len(b)
        if min(n,m)<60: continue
        L=1<<int(np.ceil(np.log2(n+m)))
        cc=sum(np.fft.irfft(np.fft.rfft(b[:,c],L)*np.conj(np.fft.rfft(a[:,c],L)),L) for c in range(3))
        lags=np.r_[np.arange(L//2),np.arange(L//2)-L//2]
        ov=np.minimum(n,m-lags)-np.maximum(0,-lags)
        ok=ov>=.5*min(n,m)
        z=np.where(ok,cc/np.maximum(ov,1)/3,-9); k=z.argmax()
        if z[k]>.5: print(s,t,'len',n,m,'offset',lags[k],'corr',round(z[k],3),'overlap',ov[k])
