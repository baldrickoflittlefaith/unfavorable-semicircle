"""Half A: can anything held say which pixels are mixed? Boosted trees, 5 parts by orbit   -> predict.txt"""
import sys; sys.path[:0]=["analysis/turned-cause"]
from decode import *
from sklearn.ensemble import HistGradientBoostingClassifier as H; from sklearn.metrics import roc_auc_score as auc
R=lambda q,k:np.rot90(q,k); TP=R(P,1); base=A&(K>=0)&(R(K,1)>=0)
g={"grey, turned grey the other way":base&(cls(P)!=1)&(cls(TP)!=1)&(cls(P)!=cls(TP)),"coloured, turned grey":base&(cls(P)==1)&(cls(TP)!=1)}
xx=np.where(ok[...,None],X,np.nan); pad=np.pad(P.astype(float),((4,4),(4,4),(0,0)),constant_values=-1); 
def nb(q,dy,dx): z=np.pad(q,((6,6),(6,6))+((0,0),)*(q.ndim-2),constant_values=np.nan); return z[6+dy:6+dy+n,6+dx:6+dx+n]
Pf=np.where(P>=0,P,np.nan).astype(float); Kf=np.where(K>=0,(K>0)*1.,np.nan); mv=[(i,j) for i in range(-4,5) for j in range(-4,5) if (i+j)%2==0 and (i or j)]
S={"place":[y,x,np.hypot(y-73,x-73),y%2,x%2,y%4,x%4,y%8,x%8],
 "own and orbit colours":[Pf[...,c] for c in range(3)]+[R(Pf,k)[...,c] for k in(1,2,3) for c in range(3)],
 "orbit mixed or not":[R(Kf,k) for k in(1,2,3)],
 "neighbours' colours":[nb(Pf.mean(-1),*d) for d in mv]+[Pf.mean(-1)],
 "neighbours of the turned place":[nb(R(Pf,1).mean(-1),*d) for d in mv]+[R(Pf,1).mean(-1)],
 "neighbours mixed or not":[nb(Kf,*d) for d in mv]}
S["everything"]=sum(S.values(),[])
fold=np.random.default_rng(4).integers(0,5,n*n)[lab]; rng=np.random.default_rng(6)
for nm,m in g.items():
    t=(K>0)[m]; print(nm,m.sum(),"mixed",t.sum(),"outside block %.3f"%(K>0)[m&~BLK].mean())
    for zn,z in(("all",m),("outside block and band",m&~BLK)):
        for s,F in S.items():
            Q=np.stack([np.asarray(f,float)[z] for f in F],1); t=(K>0)[z]; fo=fold[z]
            def run(t): 
                p=np.zeros(len(t)); 
                for i in range(5): p[fo==i]=H(max_iter=60,max_depth=4,learning_rate=.07,min_samples_leaf=15).fit(Q[fo!=i],t[fo!=i]).predict_proba(Q[fo==i])[:,1]
                return auc(t,p)
            print("  %-24s%-32s score %.3f, shuffled %s"%(zn,s,run(t),np.round([run(rng.permutation(t)) for _ in range(3)],3)),flush=True)
