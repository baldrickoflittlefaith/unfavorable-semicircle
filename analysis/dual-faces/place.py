"""D1a: longest rising chain of DUAL's or FEND's groups on the edges of a grid, in the order of a rule.  nice PYTHON -B place.py WORK dual|fend DEPTH DIAGONAL RULE...   DIAGONAL: 13, 23 or 12 (the middle of the square lies between these two places); 123 = middle of the three"""
import sys, time, os, numpy as np; sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","remesh-order")]
import rule; from points import dual, fend
BOX={"dual":((124.05,127.8,60.82),251.3,(1,1,-1)),"fend":((127.69,127.44,98.19),284.,(1,1,1))}
def groups(W,s):
    if s=="dual": P=dual(W); return P[:197120*3].reshape(-1,3,3).astype(float)
    if s=="fend": return fend(W)[88211:][:303929*3].reshape(-1,3,3).astype(float)
    return np.load(f"{W}/{s}.npy").astype(float)
def mid(T,g): return T.mean(1) if g=="123" else (T[:,int(g[0])-1]+T[:,int(g[1])-1])/2
def put(m,s,p,D): c,a,f=BOX[s.split("-")[0]]; return ((m-np.array(c)-p[:3])*np.array(f)/(a+p[3])+.5)*2**D
def fit(m,s,R,D,seed=0,n=150):
    N=len(m); T=np.linspace(0,N-1000,20).astype(int); q=np.concatenate([m[t:t+1000] for t in T]); r=np.random.default_rng(seed); f=lambda p:rule.chain(put(q,s,p,D),R,1.,1,1)[1]/len(q); p=np.zeros(4); b=f(p); w=1.
    for k in range(n):
        z=p+r.normal(0,w,4)*(r.random(4)<.5); v=f(z)
        if v>b: b,p=v,z; w=min(w*1.4,2.)
        else: w=max(w*.95,.03)
    return p,b,T
if __name__=="__main__":
    # a cut list is fitted and scored on the same 20,000 groups
    W,s,D,G=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; X=groups(W,s)
    for g in G.split(","):
        m=mid(X,g)
        for nm in sys.argv[5:]:
            t=time.time(); R=rule.rule(nm,D); p,b,T=fit(m,s,R,D); u=put(m,s,p,D); e,_=rule.chain(u,R,1.,0,1); test=np.ones(len(m),bool); [test.__setitem__(slice(a,a+1000),False) for a in T]; test=test if test.any() else ~test; e2,_=rule.chain(u,R,1.,1,1)
            np.savez(f"{W}/{s}-{D}-{g}-{nm.replace(' ','-')}.npz",p=p,e=e,e2=e2); d=u[e2>=0]-np.stack(np.unravel_index(e2[e2>=0],(3,)+(2**D,)*3)[1:],1)-.5*np.eye(3)[e2[e2>=0]//(2**D)**3]
            print("%-10s depth %d diagonal %-3s %-12s fit %.4f | placed %.4f of %d | distance %.3f boxes | grid moved %s | %.0fs"%(s,D,g,nm,b,(e[test]>=0).mean(),test.sum(),np.sqrt((d**2).sum(1).mean()),p.round(2).tolist(),time.time()-t),flush=True)
