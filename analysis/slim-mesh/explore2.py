import sys; sys.path.insert(0,"analysis/slim-mesh")
from common import *
S=joined(); R=rounds(S); W=rounds(unwaved(S))
h=np.arange(0,42,2)
f=turn(W[5],W[0]); r=W[0]-f(W[5]); n=np.linalg.norm(r,axis=1)
for it in range(8): 
    k=n<np.quantile(n,.3); f=turn(W[5][k],W[0][k]); r=W[0]-f(W[5]); n=np.linalg.norm(r,axis=1)
print("round 1 - round 6 turned back: hist of distance per 2 levels",np.histogram(n,h)[0]); print("resid sd by axis",r.std(0),"quantiles by channel",np.quantile(np.abs(r),[.1,.25,.5,.75,.9],axis=0).round(1).tolist())
print("held-out pair distance by gap, per 2 levels")
for g in (1,2,3,4,5,6):
    q=np.linalg.norm(W[:,g:]-W[:,:-g],axis=2); d=[];dv=[]
    for k in range(6):
        s=(np.delete(q,k,0)<2.5).sum(0)>=2; d+=list(q[k][s]); dv.append((W[k,g:]-W[k,:-g])[s])
    dv=np.concatenate(dv); print(g,len(d),np.histogram(d,h)[0],"by colour, |diff| quantiles 25 50 75",np.quantile(np.abs(dv),[.25,.5,.75],axis=0).round(1).tolist())
# pairs equal in >=4 rounds: list
g=1
for g in (1,2):
    q=np.linalg.norm(R[:,g:]-R[:,:-g],axis=2); s=np.where((q<2.5).sum(0)>=4)[0][:8]
    for i in s: print("place",i,"phase",i%3,"gap",g,[(R[k,i].astype(int).tolist(),R[k,i+g].astype(int).tolist()) for k in range(6)])
# are the misses patterned in time/round?
q=np.linalg.norm(W[:,1:]-W[:,:-1],axis=2); e=q<2.5; s=e.sum(0)>=3; print("which rounds equal, for pairs with >=3:",e[:,s].mean(1).round(2))
