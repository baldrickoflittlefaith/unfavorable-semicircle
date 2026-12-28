"""The certain facts only. Run from the project folder.  S[name] = red (0..38), g0, b0 (is green / blue 0? certain everywhere), G, B (exact, -1 where unknown), GL, BL (certainly at least this)."""
import sys;sys.path[:0]=["analysis/sn-bars","analysis/dithering"]
import numpy as np
from window import bounds,RULE,P as COL
SIZE={"RATE":128,"BELT":365,"BROTHER":100}
def get(n):
    s=SIZE[n];a=np.fromfile(COL+n.lower()+".col",np.uint8).reshape(50,-1)[:,:s*s].astype(int);L=bounds(a,RULE);X=np.zeros((51,s*s),bool)
    for k,w in enumerate(RULE,2):
        h=L[w]==a[k-1];X[w]|=h&(h.sum(0)==1)
    f=lambda i:np.where(X[i],L[i],-1).reshape(s,s); q=lambda i:L[i].reshape(s,s)
    return dict(red=q(3),g0=q(8)==0,b0=q(19)==0,G=f(8),B=f(19),GL=q(8),BL=q(19))
S={n:get(n) for n in SIZE}
