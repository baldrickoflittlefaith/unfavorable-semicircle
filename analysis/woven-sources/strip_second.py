"The strip's second picture: dark red or black, from DUAL's pixel.   python -B analysis/woven-sources/strip_second.py PICS.npz"
from common import *
import sys
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score as auc
Z=np.load(sys.argv[1]); D=Z["DUAL"].astype(float); v,m,y0,x0,_=parts(Z)["GOLDEN strip, second"]; h,wd=m.shape; Y=np.arange(h)+y0; r=np.abs(v-np.array([128,0,0])).max(2)<=1; use=m&(r|(v.max(2)<=24)); use[762-y0:]=False; blk=(np.arange(h)//8)%2==0
def f(X,tr,te):
    X=np.dstack([X,X.max(2)])/64; q=LogisticRegression(C=100,max_iter=3000).fit(X[tr],r[tr]).decision_function(X.reshape(-1,4)).reshape(h,wd); a=[]; w=[]
    for y in np.flatnonzero(te.any(1)):
        o=te[y]
        if 5<r[y][o].sum()<o.sum()-5: a.append(auc(r[y][o],q[y][o])); w.append(r[y][o].sum())
    return auc(r[te],q[te]),np.average(a,weights=w)
print("dark red %.3f of %d places"%(r[use].mean(),use.sum()))
for n,sp in (("rows A",blk),("rows B",~blk)):
    tr,te=use&sp[:,None],use&~sp[:,None]; g=lambda d,fl=0:f(D[Y+d][:,::-1] if fl else D[Y+d],tr,te); a=g(0); s=np.array([g(d) for d in range(-y0,769-h-y0+1,8) if abs(d)>=10])
    print("fitted on",n,"| in place: all %.3f, inside rows %.3f | %d slides: best %.3f, %.3f, middle %.3f, %.3f | flipped %.3f, %.3f"%(*a,len(s),*s.max(0),*np.median(s,0),*g(0,1)))
