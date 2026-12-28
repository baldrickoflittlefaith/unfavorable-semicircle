import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; import numpy as np
bigA={h for h,c in C.Counter(r['audio_md5'] for r in by[6]).items()}
v=by[9]+by[10]; e=np.array([r['audio_md5'] not in bigA for r in v]).astype(int); ch=np.array([int(r['c']) for r in v]); t=np.array([r['t'] for r in v]); rgb=np.array([[int(r[k]) for k in 'rgb'] for r in v])
for i in range(1100,len(v),300): print(f(t[i]),round(e[i:i+300].mean(),2),end=' | ')
w=e[1424:]; c=ch[1424:]; n=len(w)
print('\nseason10 b share',w.mean(),'by char',[w[c==k].mean() for k in(0,1)])
from math import sqrt
x=w-np.poly1d(np.polyfit(np.arange(n),w,3))(np.arange(n)); r=np.array([ (x[l:]*x[:-l]).mean()/x.var()*sqrt(n) for l in range(1,1001)]); print('autocorr max |z|',np.abs(r).max(),np.abs(r).argmax()+1,'lag1',r[0])
lum=rgb[1424:].sum(1); print('lum mean A/b',lum[w==0].mean(),lum[w==1].mean(),'se',lum.std()*sqrt(1/w.sum()+1/(n-w.sum())))
g=np.r_[0,np.diff(t[1424:])]; g=np.minimum(g,60); print('gap before A/b',g[w==0].mean(),g[w==1].mean(),'se',g.std()*sqrt(1/w.sum()+1/(n-w.sum())))
