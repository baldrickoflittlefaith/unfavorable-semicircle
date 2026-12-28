"""rows.py WORK : row-to-row likeness at every width, second by second. Is the best width a whole number of samples? -> WORK/rows_NAME.npy"""
import sys; import numpy as np; from scipy.fft import rfft,irfft
W=sys.argv[1]; SR=44100; LO,HI=8,6000
def likeness(x):
    """correlation of the second with itself w samples later, for w = 0..HI+1"""
    n=len(x); N=1<<17; X=rfft(x,N); r=irfft(X*np.conj(X),N)[:HI+2]; c=np.r_[0,np.cumsum(x*x)]; w=np.arange(HI+2); return r/np.sqrt(c[n-w]*(c[n]-c[w])+1e-12)
def best(r):
    """the shortest width whose peak is within 0.02 of the highest one, read to a fraction by a parabola"""
    p=np.flatnonzero((r[LO:HI+1]>=r[LO-1:HI])&(r[LO:HI+1]>=r[LO+1:HI+2]))+LO
    if not len(p): return 0,0.
    p=p[p>LO] if (p>LO).any() and r[LO-1]>r[LO] else p; k=p[r[p]>=r[p].max()-.02][0]; a,b,c=r[k-1:k+2]; return k+.5*(a-c)/(a-2*b+c+1e-12),b
for n in sys.argv[2:] or ('neo','form0','form1','form2'):
    x=np.load(f'{W}/{n}.npy').astype(float); x=x[0] if x.ndim==2 else x; o=[]
    for t in range(len(x)//SR): y=x[t*SR:(t+1)*SR]; y=y-y.mean(); o.append(best(likeness(y)) if y.std()>.01 else (0,0))
    o=np.array(o); np.save(f'{W}/rows_{n}.npy',o); g=o[:,1]>=.7; fr=np.abs(o[g,0]-np.round(o[g,0])); u,c=np.unique(np.round(o[g,0]).astype(int),return_counts=True); j=np.argsort(-c)[:12]
    print(n,'| seconds',len(o),'| likeness 0.7 or more in',int(g.sum()),'| of those within 0.03 of a whole width: %.2f, within 0.1: %.2f (even spread: 0.06, 0.20)'%((fr<=.03).mean() if g.any() else np.nan,(fr<=.1).mean() if g.any() else np.nan),'| widths (seconds):',', '.join('%d (%d)'%(u[q],c[q]) for q in j),flush=True)
