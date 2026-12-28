"""HARVEST: is it drawn as straight lines between 5,000 points a second, and where are those points themselves held?"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.linalg import solveh_banded
from real import read,P
F=P+'one-offs/second-channel/♐HARVEST-Zi0Xvn2AeFc.webm'
def fit(x,p,ph):
    """Best straight-line drawing with corners at ph+k*p. Returns corner heights and the share of the sound left over."""
    t=(np.arange(len(x))-ph)/p; k=np.floor(t).astype(int); a=t-k; k=k-k[0]; n=k[-1]+2; b=np.bincount(k,(1-a)*x,n)+np.bincount(k+1,a*x,n); d=np.bincount(k,(1-a)**2,n)+np.bincount(k+1,a*a,n)+1e-6; o=np.bincount(k+1,a*(1-a),n); u=solveh_banded(np.vstack([np.r_[0,o[1:]],d]),b); y=(1-a)*u[k]+a*u[k+1]; return u,((x-y)**2).sum()/(x**2).sum()
if __name__=='__main__':
    print('time s | left over with corners every 8.82 samples, best and worst start, start | same, every 8.60, 9.04 samples | share of the jumps between neighbouring points that falls on every 8th point (even: 0.125), and which of 2..16 stands out most')
    for a in list(np.linspace(100,34000,18).round())+[13000,15000,17500,20000,21500]:
        x=read(F,a,20,0); 
        if (x**2).mean()<1e-8: print(a,'silent'); continue
        g=np.arange(0,8.82,.21); s=x[:88200]; r=[fit(s,8.82,q)[1] for q in g]; q=g[int(np.argmin(r))]; w=[min(fit(s,p,v)[1] for v in g) for p in (8.6,9.04)]; u,e=fit(x,8.82,q); D=np.diff(u)[2:-2]**2; sh=lambda m:np.bincount(np.arange(len(D))%m,D,m).max()/D.sum(); best=max(range(2,17),key=lambda m:sh(m)*m)
        print('%6.0f'%a,'| %.4f %.4f at %.2f (file sample %.2f of 8.82) | %.4f %.4f | %.3f, best %d (%.3f)'%(min(r),max(r),q,(round(a*44100)+q)%8.82,*w,sh(8),best,sh(best)),flush=True)
