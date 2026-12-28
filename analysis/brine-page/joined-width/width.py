"""BRINE: which row length lines up single videos, and which the 16 joined? Run from the project folder: nice PYTHON -B analysis/brine-page/joined-width/width.py > width.txt  (numpy). Rows one or more apart are compared."""
import numpy as np,glob,re
f=sorted(glob.glob('viewer/composites/brine/*.rgb'),key=lambda x:int(re.findall(r'(\d+)\D*$',x)[0])); V=[np.fromfile(x,'u1').reshape(-1,3).astype(float) for x in f]; print(len(V),{len(v) for v in V},f[:2])
def like(x,w):                       # frame n against the colour w frames earlier (fractional, between the two nearest)
    n=np.arange(int(np.ceil(w))+1,len(x)); t=n-w; i=np.floor(t).astype(int); a=(t-i)[:,None]; y=x[i]*(1-a)+x[i+1]*a
    p=x[n]-x[n].mean(0); q=y-y.mean(0); return (p*q).sum()/np.sqrt((p*p).sum()*(q*q).sum())
W=np.round(np.arange(538,543.51,.05),2)
# whole rows apart: 1 row and k rows, so that a slant adds up
def scan(x,k): s=np.array([like(x,k*w) for w in W]); return W[s.argmax()],s
J=np.concatenate(V)
for k in (1,2,4,7): r=[scan(v,k)[0] for v in V]; print('inside single videos,',k,'rows apart: best width, middle %.2f, from %.2f to %.2f'%(np.median(r),min(r),max(r)))
for k in (1,5,10,20,40): b,s=scan(J,k); print('all 16 joined,',k,'rows apart: best %.2f | at 540.55 %.3f | at 540.70 %.3f'%(b,s[np.abs(W-540.55).argmin()],s[np.abs(W-540.7).argmin()]))
