import sys; o=sys.argv[1]
import numpy as np
from scipy.optimize import minimize
z=np.load(o+"/colour.npz"); C,N=z["C"],z["N"]; rng=np.random.default_rng(0)
def top(x,n=400000,hi=.42,m=14):
    x=x-x.mean(0); g=rng.uniform(-hi,hi,(n,3)); r=np.linalg.norm(g,axis=1); g=g[(r>.075)&(r<hi)&(g[:,0]>0)]; v=np.concatenate([np.abs(np.exp(2j*np.pi*(g[a:a+4000]@x.T).astype("f4")).mean(1)) for a in range(0,len(g),4000)]); out=[]
    for j in np.argsort(-v)[:400]:
        f=lambda q:-abs(np.exp(2j*np.pi*(x@q)).mean()); p=minimize(f,g[j],method="Nelder-Mead",options=dict(xatol=1e-5,initial_simplex=g[j]+np.r_[np.zeros((1,3)),np.eye(3)*.004])); q=p.x*np.sign(p.x[0])
        if all(np.linalg.norm(q-h)>.008 for _,h in out): out.append((-p.fun,q))
        if len(out)>=m: break
    out.sort(key=lambda t:-t[0]); return out
for nm,ks in (("rounds 1-5",range(5)),("round 1",(0,)),("round 3",(2,)),("round 6",(5,))):
    x=np.concatenate([C[k][N[k]>1] for k in ks]); w=top(x); print(nm,len(x),"points, chance",round(len(x)**-.5,3)); 
    for v,q in w[:14]: print("   strength",round(v,3),"vector",q.round(4).tolist(),"spacing",round(1/np.linalg.norm(q),2))
    if nm=="rounds 1-5": np.save(o+"/waves.npy",np.array([q for _,q in w])); G=np.array([q for _,q in w]); print("angles between the first six",np.degrees(np.arccos(np.clip((G[:6]@G[:6].T)/np.outer(np.linalg.norm(G[:6],axis=1),np.linalg.norm(G[:6],axis=1)),-1,1))).round(0).tolist())
