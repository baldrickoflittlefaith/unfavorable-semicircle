"""Stricter control for the common phrase, added 25 December 2026 after the result was known.   python -B rhythm_control.py > rhythm_control.txt
Notes are exchanged only between beats at the same place of the 17-beat rhythm (4, 4, 4, 5), so the rhythm itself stays complete.
Mark, written before the run: at most 1% of 20,000 such orders reach the sum of 13. Otherwise the rhythm alone explains the phrase."""
import numpy as np
from compare import row
from phrase import score
rng=np.random.default_rng(1); R={p:row(p) for p in (2,3)}; M={p:[{q for i,q in s if i==0} for s in R[p][0]] for p in R}
def order(n):
    o=np.arange(n)
    for r in range(17): k=np.arange(r,n,17); o[k]=rng.permutation(k)
    return o
print('observed',score(M[2],M[3],np.arange(len(M[3]))[None])[0][0])
for a,b in((2,3),(3,2)):
    v=np.concatenate([score(M[a],M[b],np.array([order(len(M[b])) for _ in range(100)]))[0] for _ in range(100)])
    print('order of part %d mixed: middle %d, 99%% %d, highest %d, share reaching 13: %.4f'%(b,np.median(v),np.quantile(v,.99),v.max(),(v>=13).mean()))
