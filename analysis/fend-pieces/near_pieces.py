"""Practice case only: how much the surplus drifts, near the pieces and elsewhere.  PYTHON -B near_pieces.py WORK; writes WORK/diag.npz for two_rates.py"""
import sys; from decide import *
W=sys.argv[1]; C=Calc(W,"practice"); Z=np.load(W+"/practice-sent.npz"); c=Z["c"][CH:].astype(float); e=np.random.default_rng(0).normal(0,1,c.shape); m=(c+.5*e).reshape(-1,3,3).mean(1); r,_=pairs(C,m); D,M,A,raw=groups(C,r); t=truth(C,Z)
near=~(cKDTree(C.X[~C.kept]).query(C.X,distance_upper_bound=2.2)[0]>2.2); cn=np.cumsum(near&C.kept); g=np.searchsorted(np.cumsum(C.kept),M); B=cn[g].astype(float)
np.savez(W+"/diag.npz",D=D,M=M,A=A,t=t,B=B,size=C.size,n5=C.n5,share=np.array(share(C,m)))
d=np.diff(D-A@t); dm=np.diff(M); db=np.diff(B); print("drift of the surplus, by the number of main squares between two groups"); 
for a,b in ((0,30),(30,60),(60,120),(120,300),(300,1000),(1000,1e9)): w=(dm>=a)&(dm<b); print(a,b,w.sum(),"rms %.1f mad %.1f"%(np.sqrt((d[w]**2).mean()),np.median(abs(d[w]))*1.48),"near share %.2f"%(db[w].sum()/dm[w].sum()), "var per m %.2f"%((d[w]**2).sum()/dm[w].sum()))
w=db==0; print("no near:",w.sum(),(d[w]**2).sum()/dm[w].sum()); w=db>0; X=np.stack([dm[w]-db[w],db[w]],1); print("near",w.sum(),np.linalg.lstsq(X,d[w]**2,rcond=None)[0]); print("biggest",np.sort(abs(d))[::-1][:30].round())
# lag correlation of increments
print("lag1",np.corrcoef(d[1:],d[:-1])[0,1]); print("total abs", (d**2).sum(), "top 1%", np.sort(d**2)[::-1][:len(d)//100].sum())

