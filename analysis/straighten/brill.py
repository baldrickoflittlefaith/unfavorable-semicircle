"""BRILL: numbers withheld, gaps found from the colours, compared with the numbers. Width 1,000 is known."""
import sys,time;sys.path.insert(0,'analysis/straighten')
from st import *
x,num=brill(); n=len(x); bg=density(x); true=num.astype(int); tj=np.flatnonzero(np.diff(true)>1)+1; tk=np.diff(true)[tj-1]-1; a=np.repeat(tj,tk); print('videos',n,'lost',tk.sum(),flush=True)
def m(a,b,tol):
    u=v=c=0
    while u<len(a) and v<len(b):
        if abs(a[u]-b[v])<=tol: c+=1;u+=1;v+=1
        elif a[u]<b[v]: u+=1
        else: v+=1
    return c
def tell(name,p):
    r=np.diff(np.r_[-1,p])-1; r[0]=0; b=np.repeat(np.arange(n),r); d=p-p[0]-(true-true[0]); print(f'{name}: placed {len(b)};',' '.join(f'within {t}: found {m(a,b,t)/len(a):.0%}, true {m(a,b,t)/max(1,len(b)):.0%};' for t in (2,5,25)),f'exact place {(d==0).mean():.1%}, within one {(abs(d)<=1).mean():.1%}; upright',up(p,true,1000,1000),flush=True)
for D in (2,4):
    r=None
    for at in ((0,1),(1,2),(1,3)):
        q=evidence(x,1000,bg,D,at,None,G=400,passes=2)
        if r is None or q.e>r.e: r=q
    tell(f'D{D} forward, rates {[RL[k] for k in r.a]}',np.arange(n)+r.g)
    t=time.time(); o,lp,w,ac=draw(x,1000,r.g,D=D,bg=bg,rate=r.rate,moves=200000); P_=[place(*v) for v in o]; c,v=middle(P_,1000); tell(f'D{D} drawn, agreement {v:.2f}, {time.time()-t:.0f} s',c)
