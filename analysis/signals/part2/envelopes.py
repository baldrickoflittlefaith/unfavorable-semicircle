#!/usr/bin/env python3
"""Handshake as free-running oscillators with one brightness curve each. python3 -I envelopes.py 'file|channel|start|length' OUT.npz [DEC]
Model: clip( sum_k A_k(t) cos(2 pi f_k t + p_k) ), A_k >= 0 on linear knots. f_k and p_k are refined by re-solving with the quadrature part allowed and regressing its phase on time.
Prints held-out error for several sets of tones, for one fixed phase per tone, and saves the curves."""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,numpy as np; sys.path.insert(0,PROJECT + "/analysis/signals/part2"); from declip import get,levels
def hat(t,km):
    K=int(t[-1]/km)+2; u=t/km; i=u.astype(int); w=u-i; H=np.zeros((len(t),K)); a=np.arange(len(t)); H[a,i]=1-w; H[a,i+1]=w; return H
def solve(t,x,F,P,km,lam,quad=None,pos=True,hold=None,ridge=.002,it=40,cut=.93):
    hi,lo=levels(x); H=hat(t,km); K=H.shape[1]; C=[H*np.cos(2*np.pi*f*t+p)[:,None] for f,p in zip(F,P)]
    if quad is not None: C+=[-H*np.sin(2*np.pi*f*t+p)[:,None] for f,p in zip(F,P)]
    B=np.hstack(C); m=len(C); D=np.diff(np.eye(K),2,axis=0); S=len(t)/K; G=np.kron(np.eye(m),lam*S*D.T@D)+ridge*S*np.eye(m*K)
    if quad is not None: G[len(F)*K:,len(F)*K:]+=quad*S*np.eye(len(F)*K)
    u=(x<cut*hi)&(x>cut*lo); up=x>=cut*hi; dn=x<=cut*lo; ok=np.ones(len(t),bool) if hold is None else ~hold; y=np.where(up,hi,np.where(dn,lo,x)); act=ok.copy(); neg=np.zeros(m*K,bool)
    for k in range(it):
        A=B[act]; M=A.T@A+G+np.diag(np.where(neg,1e4*S,0)); s=np.linalg.solve(M,A.T@y[act]); p=B@s
        new=ok&(u|(up&(p<hi))|(dn&(p>lo))); nn=(s<0)|(neg&(s<1e-9)&((A.T@(y[act]-A@s))<0)) if pos else neg
        if pos and quad is not None: nn[len(F)*K:]=False
        if (new==act).all() and (nn==neg).all(): break
        act,neg=new,nn
    return s.reshape(m,K),p,K,(hi,lo)
def held(t,x,F,P,km,lam,**k):
    b=(t/.003).astype(int); e=[];g=[]
    for sd in(1,2,3):
        H=(np.random.default_rng(sd).random(b.max()+1)<.1)[b]; s,p,K,(hi,lo)=solve(t,x,F,P,km,lam,hold=H,**k); c=np.clip(p,lo,hi); e.append(np.mean((c[H]-x[H])**2)); g.append(np.mean((c[~H]-x[~H])**2))
    return np.sqrt(np.mean(e)),np.sqrt(np.mean(g))
def refine(t,x,F,P,km=.015,lam=.1,rounds=12,quad=.02,only=None,verbose=False):
    F,P=F.copy(),P.copy(); n=len(F)
    for r in range(rounds):
        s,p,K,_=solve(t,x,F,P,km,lam,quad=quad,pos=False); c=s[:n]+1j*s[n:]; T=np.arange(K)*km
        for k in range(n):
            w=np.abs(c[k])**2; z=(c[k]*np.abs(c[k])).sum()
            if (c[k].real*w).sum()<0: P[k]+=np.pi; c[k]*=-1
            ph=np.angle(c[k]*np.exp(-1j*np.angle(z))); w=w*(abs(ph)<1.5)+1e-9; m=(w*T).sum()/w.sum(); sl=(w*(T-m)*ph).sum()/(w*(T-m)**2).sum(); P[k]+=.7*(np.angle(z)-sl*m); F[k]+=.7*sl/2/np.pi
    return F,P%(2*np.pi),c
if __name__=="__main__":
    t,x=get(sys.argv[1],int(sys.argv[3]) if len(sys.argv)>3 else 8)
    F0=np.array([15.9,26.4,43.1,70.2,114.35,185.8,302.26,491.73]); P=np.zeros(8)
    # start phases from the free fit
    s,p,K,_=solve(t,x,F0,P,.015,.1,quad=0,pos=False); c=s[:8]+1j*s[8:]; P=np.angle((c*abs(c)).sum(1)); F,P,c=refine(t,x,F0,P,rounds=15)
    print("tones",F.round(2),"phases",np.degrees(P).round()); print("ratios",(F[1:]/F[:-1]).round(4))
    for km,lam in((.015,.1),(.01,.02),(.01,.1),(.0075,.05),(.0075,.5),(.005,.2),(.005,1)): print("one phase per tone, knots %.4f smooth %.2f: held-out %.4f fitted %.4f"%((km,lam)+held(t,x,F,P,km,lam)),flush=True)
    np.savez(sys.argv[2],F=F,P=P)
