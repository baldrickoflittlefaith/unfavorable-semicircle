"""Marks 2a-2c in half B   -> stages.txt"""
import sys; sys.path[:0]=["analysis/turned-cause"]
from decode import *
from sklearn.ensemble import HistGradientBoostingClassifier as H; from sklearn.metrics import roc_auc_score as auc
TP=np.rot90(P)
def sets(h): b=h&(K>=0)&(cls(TP)>=0)&(cls(TP)!=1); return {"coloured":b&(cls(P)==1),"black and white":b&(cls(P)!=1)&(cls(P)>=0)&(cls(P)!=cls(TP))}
for nm,h in(("A (seen)",A),("B",Bh)):
    print(nm)
    for k,m in sets(h).items():
        o=[]; 
        for z in(BLK,~BLK): t=(K>0)[m&z]; o.append((t.mean(),(t.mean()*(1-t.mean())/len(t))**.5,len(t)))
        print("  2a %-16s mixed in block and band %.3f+-%.3f (%d), outside %.3f+-%.3f (%d), apart %.1f errors"%((k,)+o[0]+o[1]+(abs(o[0][0]-o[1][0])/np.hypot(o[0][1],o[1][1]),)))
    for k,kk,c in(("coloured",2,1),("black",1,0),("white",1,2)):
        for s,w in((2,"white"),(0,"black")): m=h&(K==kk)&(cls(P)==c)&(cls(TP)==s); print("  2b own pixel %-9s place shows %s: C the same in %d of %d (%.2f), coloured in %d"%(k,w,(cls(C)==s)[m].sum(),m.sum(),(cls(C)==s)[m].mean(),(cls(C)==1)[m].sum()))
F=np.stack([y,x],-1)
for k in("coloured","black and white"):
    a,b=sets(A)[k],sets(Bh)[k]&~BLK; q=H(max_iter=60,max_depth=4,learning_rate=.07,min_samples_leaf=15).fit(F[a],(K>0)[a]).predict_proba(F[b])[:,1]; print("2c map of A on B outside the block,",k,"score %.3f"%auc((K>0)[b],q),b.sum())
