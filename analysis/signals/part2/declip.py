#!/usr/bin/env python3
"""Undo the handshake's clipping. python3 -I declip.py 'file|channel|start|length' OUT.npz [KNOT_MS] [RATIO] [free-frequency scan: scan]
The copy in ZUFCHO is a hard-clipped sum of steady tones. Unclipped samples must be matched exactly; clipped samples only have to be at or beyond the clip level.
Each tone gets two slowly varying coefficients (cos, sin) on linear knots. Squared-hinge least squares, active set. 1 in 10 unclipped 3 ms blocks is held out as a check."""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,numpy as np; sys.path.insert(0,PROJECT + "/analysis/signals"); from spec import load
R=44100
def get(j,dec=5):
    f,c,t,d=j.split("|"); x=load(f,float(t),float(d))[:,int(c)].astype(float); return np.arange(0,len(x),dec)/R,x[::dec]
def levels(x):
    h=lambda v:np.median(v[v>.75*v.max()]); return h(x),-h(-x)
def basis(t,F,km):
    K=int(t[-1]/km)+2; u=t/km; i=u.astype(int); w=u-i; H=np.zeros((len(t),K)); a=np.arange(len(t)); H[a,i]=1-w; H[a,i+1]=w
    return np.hstack([H*(np.cos(2*np.pi*f*t)[:,None]) for f in F]+[H*(np.sin(2*np.pi*f*t)[:,None]) for f in F]),K
def fit(t,x,F,km=.012,lam=.02,ridge=.002,hold=None,it=25,B=None,cut=.93):
    hi,lo=levels(x); B,K=basis(t,F,km) if B is None else B; u=(x<cut*hi)&(x>cut*lo); up=x>=cut*hi; dn=x<=cut*lo; ok=np.ones(len(t),bool) if hold is None else ~hold; n=B.shape[1]
    D=np.zeros((K,K)); 
    for i in range(1,K-1): D[i,i-1:i+2]=[1,-2,1]
    G=lam*np.kron(np.eye(2*len(F)),D.T@D)*len(t)/K+ridge*np.eye(n)*len(t)/K; use=u&ok; y=np.where(up,hi,np.where(dn,lo,x)); act=use|(ok&(up|dn))
    for k in range(it):
        A=B[act]; s=np.linalg.solve(A.T@A+G,A.T@y[act]); p=B@s; new=use|(ok&up&(p<hi))|(ok&dn&(p>lo))
        if (new==act).all(): break
        act=new
    return s,p,u,K,(hi,lo)
def held(t,x,F,**k):
    rng=np.random.default_rng(1); b=(t/.003).astype(int); h=rng.random(b.max()+1)<.1; H=h[b]; s,p,u,K,(hi,lo)=fit(t,x,F,hold=H,**k); q=H&u; c=np.clip(p,lo,hi)
    return np.sqrt(np.mean((c[H]-x[H])**2))/hi, np.sqrt(np.mean((c[~H]-x[~H])**2))/hi
if __name__=="__main__":
    t,x=get(sys.argv[1]); print("levels",levels(x),len(x))
    for r in (1.628,):
        for lo_,hi_ in((0,5),(-1,5),(-2,5),(-3,5),(-4,5),(-2,6),(-2,7),(-3,6)):
            F=70.1*r**np.arange(lo_,hi_); print(np.round(F,1),"held-out, fitted error: %.4f %.4f"%held(t,x,F),flush=True)
