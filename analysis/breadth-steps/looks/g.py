import numpy as np,sys
BP,BS=sys.argv[1]+"/bp",sys.argv[1]+"/bs"; sys.argv=["",BP,BS]; sys.path[:0]=["analysis/breadth-steps","analysis/breadth-model"]; import path as P
from numpy import bincount as bc
W=np.flatnonzero(P.inner); D0=18464+98816+768*15; E0=D0+16*386*15; q=np.arange
P.CUT=2.6; P.SIG=.6; e0=P.e0; Q=P.places(); S0=P.slots(e0); 
def count(s):
    d=s[(s>=D0)&(s<E0)]-D0; y=s[(s>=18464)&(s<18464+98816)]-18464; e=s[s>=E0]-E0; o=s[(s>=18464+98816)&(s<D0)]-18464-98816
    n=bc(e//225,minlength=768)+bc(o//15,minlength=768); return bc(d//15%386,minlength=386)+bc(y%386,minlength=386), n
def go(sub,rounds=(12,20,22),rE=(5,8,8)):
    s=np.load(BS+"/path.npy")[:,0].astype(int); s=s[sub]; c,n=count(s[s>=0])
    for a,b in zip(rounds,rE):
        f=len(sub)/len(W); ok=c>=a*f; oe=n>=b*f; T={}
        for nm in S0:
            sl,A,B=S0[nm]; m=(ok[A[2]]&ok[B[2]]) if nm in"YZ" else oe[(sl-18464-98816)//15 if nm=="own0" else (sl-E0)//225]; T[nm]=(sl[m],tuple(x[m] for x in A),tuple(x[m] for x in B))
        I,sl,M=P.cands(Q,T,sub); p=P.path(I,sl,M); c,n=count(sl[p]); print("corners",ok.sum(),"edges",oe.sum(),"cand",round(len(I)/len(sub),1),"on path",round(len(p)/len(sub),4),flush=True)
    print(np.sort(c[c>0]).tolist()); print(np.sort(n[n>0]).tolist()); return ok,oe,c,n,I[p],sl[p],M[p]
r=go(W); np.savez(BS+"/inner.npz",ok=r[0],oe=r[1],c=r[2],n=r[3],i=r[4],s=r[5],m=r[6])
