"Exploration that gave the rule: how sharp the steps are, and the straight-line fit (all rows; not a test).   python -B analysis/golden-stripes/steps.py PICS.npz"
from common import *
M=D[Y][:,1152-XS].astype(int); ok=((Y<364)[:,None])&(lab>=0); g=M[...,1]
print("lit by green",[(k,int((ok&(g==k)).sum()),round((lab[ok&(g==k)]>0).mean(),2)) for k in range(152,168)])
for n,p in (("dark red/red",(1,3)),("olive/orange",(2,4))):
    print(n,[(k,int((ok&(g==k)&np.isin(lab,p)).sum()),round((lab[ok&(g==k)&np.isin(lab,p)]==p[1]).mean(),2)) for k in range(216,232) if (ok&(g==k)&np.isin(lab,p)).any()])
# olive/darkred: sharpness against the linear score
u=ok&np.isin(lab,(1,2)); s=M[...,2]+.5*M[...,1]-.5*M[...,0]
print("olive by b+(g-r)/2",[(k,int((u&(np.floor(s)==k)).sum()),round((lab[u&(np.floor(s)==k)]==2).mean(),2)) for k in range(145,175)])
# do identical DUAL colours always give the same colour?
from collections import defaultdict
d=defaultdict(list)
for c,l in zip(M[ok&(lab>0)],lab[ok&(lab>0)]): d[tuple(c)].append(l)
n=sum(len(v) for v in d.values() if len(v)>1); a=sum(max(np.bincount(v)) for v in d.values() if len(v)>1); print("identical DUAL colours:",len(d),"places sharing one",n,"agree with the commonest %.4f"%(a/n))
# wrong shift? agreement near neighbours: accuracy with source shifted by a pixel or a row
from sklearn.linear_model import LogisticRegression
for dy in (-1,0,1):
    for dx in (-2,-1,0,1,2):
        X=D[Y+dy][:,1152-XS+dx]; c=LogisticRegression(C=1e3,max_iter=3000).fit(X[u],lab[u]==2); print(dy,dx,"%.4f"%c.score(X[u],lab[u]==2),end=" ")
print("\nstraight-line fits, weights of red, green, blue and offset, all rows")
for p,n in (((2,),(1,)),((4,),(3,)),((3,4),(1,2))):
    m=(Y<364)[:,None]&np.isin(lab,p+n); c=LogisticRegression(C=1e4,max_iter=5000).fit(M[m],np.isin(lab[m],p)); w=c.coef_[0]; k=np.abs(w).max(); print([NAMES[i] for i in p],"against",[NAMES[i] for i in n],np.round(w/k,3),round(c.intercept_[0]/k,1),"right %.4f"%c.score(M[m],np.isin(lab[m],p)))
