"The strip's first picture: which colour a dot has, from DUAL's pixel. Fitted on half the rows, tested on the other half, against slides.   python -B analysis/woven-sources/strip_rule.py PICS.npz"
from common import *
import sys
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
Z=np.load(sys.argv[1]); D=Z["DUAL"].astype(float); v,m,y0,x0,_=parts(Z)["GOLDEN strip, first"]; m=m.copy(); m[762-y0:]=False   # last rows: DUAL jumps about there
C=np.array([(128,0,0),(128,0,128),(128,)*3,(128,128,0)]); N=["dark red","purple","grey","olive"]; lab=np.full(m.shape,-1)
for i,c in enumerate(C): lab[np.abs(v-c).max(2)<=1]=i
h,wd=m.shape; Y=np.arange(h)+y0; use=m&(lab>=0); G=np.isin(lab,(2,3)); B=np.isin(lab,(1,2)); blk=(np.arange(h)//8)%2==0
src=lambda dy,fl=0: D[Y+dy][:,::-1][:,:wd] if fl else D[Y+dy][:,x0:x0+wd]
print("coloured dots",use.sum(),{n:int((lab[use]==i).sum()) for i,n in enumerate(N)},"| commonest alone %.3f"%(np.bincount(lab[use]).max()/use.sum()))
def lin(X,tr,te):
    p=[]
    for q in (G,B):
        if len(set(q[tr]))<2: p.append(np.full(te.sum(),q[tr][0])); continue
        c=LogisticRegression(C=1e3,max_iter=3000).fit(X[tr]/64,q[tr]); p.append(c.predict(X[te]/64)); W.append((c.coef_[0]/np.abs(c.coef_[0]).max(),-c.intercept_[0]/np.abs(c.coef_[0]).max()*64))
    g,b=p; return (np.where(g,np.where(b,2,3),np.where(b,1,0))==lab[te]).mean()
def tree(X,tr,te): return (DecisionTreeClassifier(max_leaf_nodes=24,min_samples_leaf=50).fit(X[tr],lab[tr]).predict(X[te])==lab[te]).mean()
rowmix=lambda te:sum(np.bincount(lab[y][te[y]]).max() for y in range(h) if te[y].any())/te.sum()
for nm,sp in (("rows A",blk),("rows B",~blk)):
    tr,te=use&sp[:,None],use&~sp[:,None]; W=[]; a=lin(src(0),tr,te); w=list(W); b=tree(src(0),tr,te); s=[(lin(src(d),tr,te),tree(src(d),tr,te),d) for d in range(-y0,769-h-y0+1,12) if abs(d)>=10]
    print("fitted on",nm,"| two straight cuts %.3f right, tree %.3f | %d slides: best %.3f, %.3f | flipped %.3f, %.3f | naming each test row's own commonest colour %.3f"%(a,b,len(s),max(q[0] for q in s),max(q[1] for q in s),lin(src(0,1),tr,te),tree(src(0,1),tr,te),rowmix(te)))
    for t,(c,k) in zip(("green on when","blue on when"),w): print("    %s %+.2f red %+.2f green %+.2f blue >= %.0f"%(t,*c,k))
print("tree fitted on rows A, one step away:",{(dy,dx):round(tree(D[np.minimum(Y+dy,768)][:,np.clip(np.arange(wd)+dx,0,768)],use&blk[:,None],use&~blk[:,None]),3) for dy,dx in ((0,0),(-1,0),(1,0),(0,-1),(0,1),(0,-4),(0,4),(0,-30),(0,30))})
