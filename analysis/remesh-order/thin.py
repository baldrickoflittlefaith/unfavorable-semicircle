"""Exploring: the video control with groups taken out, or its middles moved, beside LOCUS.  nice PYTHON -B analysis/remesh-order/thin.py WORK > analysis/remesh-order/thin.txt"""
import sys; sys.path[:0]=["analysis/remesh-order"]
import numpy as np, fit, rule
from mesh import solve
W=sys.argv[1]; R=rule.remesh(7); r=np.random.default_rng(3)
def go(nm,X,p):
    m=fit.put(X.mean(1),p,7); e,_=rule.chain(m,R,1.,0,1); ok=e>=0; c,h=rule.closure(e,128); d,x,y,z=np.unravel_index(e[ok],(3,128,128,128)); q=m[ok]-np.stack([x,y,z],1)-.5*np.eye(3)[d]; _,e2,_,_=solve(X,p,R); c2,h2=rule.closure(np.where(e2>=0,e2//2,-1),128)
    nn=[np.median(np.linalg.norm(m[l:]-m[:-l],axis=1)) for l in (1,2,4,8)]; n=np.cross(X[:,2]-X[:,0],X[:,3]-X[:,1]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9
    print("%-22s placed %.4f dist %.3f squares a group %s even %.3f | after B2 placed %.3f even %.3f | step at 1,2,4,8 %s | faces in line at 1,2 %s"%(nm,ok.mean(),(q**2).sum(1).mean()**.5,(h[1:]/len(m)).round(2).tolist(),c,(e2>=0).mean(),c2,np.round(nn,2).tolist(),[round(float((n[l:]*n[:-l]).sum(1).mean()),2) for l in (1,2)]),flush=True)
X=fit.load(W,"v-dense-SMOOTH")+np.random.default_rng(1).normal(0,.3,3); p=np.load(W+"/v-dense-SMOOTH-7-remesh.npz")["p"]
go("control",X,p)
for f in (.8,.67,.5): go("keep %.2f, at random"%f,X[np.sort(r.permutation(len(X))[:int(f*len(X))])],p); go("keep %.2f, evenly"%f,X[(np.arange(int(f*len(X)))/f).astype(int)],p)
for s in (.15,.3): go("middles moved %.2f"%s,X+r.normal(0,s,(len(X),1,3))*fit.H,p); go("corners moved %.2f"%s,X+r.normal(0,s,(len(X),4,3))*fit.H,p)
go("LOCUS",fit.load(W,"locus-cut"),np.load(W+"/locus-cut-7-remesh.npz")["p"])
from solid import solve as find, held, seed
def out(nm,X,p):
    m=fit.put(X.mean(1),p,7); q=np.random.default_rng(4); h=q.random(len(m))<.1; seed(1); S,F,e=find(m[~h],R); a,b,_=held(m,h,R,F,e,q); print("held out, %-28s a face there %.3f, wrong place %.3f, placed %.3f"%(nm,a,b,(e>=0).mean()),flush=True)
C=fit.load(W,"v-dense-SMOOTH")+np.random.default_rng(1).normal(0,.3,3); pc=np.load(W+"/v-dense-SMOOTH-7-remesh.npz")["p"]
for f in (1,.8,.67):
    for s in (0,.2,.3): k=np.sort(r.permutation(len(C))[:int(f*len(C))]); out("keep %.2f, moved %.2f"%(f,s),C[k]+r.normal(0,s,(len(k),1,3))*fit.H,pc)
out("LOCUS",fit.load(W,"locus-cut"),np.load(W+"/locus-cut-7-remesh.npz")["p"])
