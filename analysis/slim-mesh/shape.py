import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
import numpy as np
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.optimize import minimize
z=np.load(o+"/colour.npz"); C,N,V=z["C"],z["N"],z["V"].astype(float); rng=np.random.default_rng(0)
def white(x): m=x.mean(0); w,v=np.linalg.eigh(np.cov((x-m).T)); return (x-m)@v/np.sqrt(w)
B=20; R=3.6
def dens(x,s=1.2): i=np.floor((x+R)/(2*R)*B).astype(int); k=((i>=0)&(i<B)).all(1); g=np.zeros((B,)*3); np.add.at(g,tuple(i[k].T),1); return gaussian_filter(g,s)
def corr(D,x): h=dens(x); return np.corrcoef(D.ravel(),h.ravel())[0,1]
def best(D,g,n=6000,m=30):
    r=[]
    for _ in range(n):
        q,u=np.linalg.qr(rng.normal(size=(3,3))); q=q*np.sign(np.diag(u)); q*=np.sign(np.linalg.det(q)); r.append((corr(D,g@q),q))
    r.sort(key=lambda t:-t[0]); out=[]
    for c,q in r[:m]:
        f=lambda p:-corr(D,g@p[:9].reshape(3,3)+p[9:]); p=minimize(f,np.r_[q.ravel(),0,0,0],method="Powell",options=dict(maxiter=6,xtol=.01,ftol=1e-4)); out.append((-p.fun,p.x))
    out.sort(key=lambda t:-t[0]); return r[0][0],out
g=white(V); pc=white(rng.multivariate_normal([0]*3,np.eye(3),len(V)))
W=[white(C[k][N[k]>0]) for k in range(5)]; print("two rounds with each other (own axes, up to sign)",max(corr(dens(W[0]),W[1]*np.array(s)) for s in np.ndindex(2,2,2) for s in [np.array(s)*2-1]).round(3))
D=dens(W[0])
for nm,G in (("grid shape",g),("mirrored",g*[-1,1,1]),("plain cloud",pc)):
    a,b=best(D,G); print(nm,"best turn",round(a,3),"refined",[round(x[0],3) for x in b[:6]],flush=True)
    if nm!="plain cloud": np.save(o+f"/map_{nm[:4]}.npy",b[0][1])
