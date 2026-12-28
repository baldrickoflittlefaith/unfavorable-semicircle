"""Practice case only: a second drift rate near the pieces, and less weight for large jumps. Tried and not taken.  PYTHON -B two_rates.py WORK"""
import sys,numpy as np
z=np.load(sys.argv[1]+"/diag.npz"); D,M,A,t,B,size,n5=[z[k] for k in ("D","M","A","t","B","size","n5")]; n,h=z["share"]; p=np.arange(len(t))<n5; T=t>=.5
d=np.diff(np.r_[0,D]); dm=np.diff(np.r_[0,M]); db=np.diff(np.r_[0,B]); dA=np.diff(np.vstack([np.zeros(A.shape[1]),A]),axis=0)
def solve(v1,v2,v3,c,robust=0):
    s=v1*(dm-db)+v2*db+v3; w=1/s
    for it in range(robust+1):
        Z=np.column_stack([dA,dm]); pr=np.r_[np.full(len(t),4.),1e4]; mu=np.r_[np.full(len(t),.5),0]; V=np.linalg.inv(Z.T@(Z*w[:,None])+np.diag(pr)); x=V@(Z.T@(w*d)+pr*mu); r=d-Z@x
        w=1/s*(c+1)/(c+r*r/s) if robust else w
    return x[:-1],np.sqrt(np.diag(V))[:-1]
def rep(n_,x,se):
    ok=(x>.5)==T; f=1/np.maximum(1/se**2-4,1e-12); print(n_," ".join("%d+: %.3f"%(l,ok[p&(size>=l)].mean()) for l in (5,20,50,100)),"| big",(p&(f<1)).sum(),"%.3f"%ok[p&(f<1)].mean(),"| sure",(p&(abs(x-.5)>1.64*se)).sum(),"%.3f"%ok[p&(abs(x-.5)>1.64*se)].mean())
for v in ((3,3,2),(1,3,2),(1,10,2),(1,33,2),(.5,33,2),(1,100,2)): rep(v,*solve(*v,4)); rep("  robust",*solve(*v,4,8))
print("base rate present 20+",T[p&(size>=20)].mean()); both=p&(n>=5)&(size>=20); print("both decidable",both.sum())
