"""Place shapes on their grid and measure the placed share (A) and closure (B) for one rule. nice PYTHON -B analysis/remesh-order/fit.py WORK SHAPE DEPTH RULE..."""
import sys, time, numpy as np; sys.path[:0]=["analysis/remesh-order"]
import rule
H=158.11/128
def control(W,name):
    P=np.load(f"{W}/{name}.npz")["P"].astype(float); r=np.random.default_rng(7); Z=np.load(W+"/noise.npz"); n=len(P); f=P[:,[0,1,2,2,3,0]].reshape(-1,3).copy()
    g=f.copy(); g[1:]=.9*f[1:]+.1*f[:-1]; g=g.reshape(-1,6,3); C=np.stack([g[:,0],g[:,1],g[:,2:4].mean(1),g[:,4]],1)
    e=r.multivariate_normal(np.zeros(3),Z["cor"],(n,4)); e-=e.mean(1,keepdims=True); return C*H+r.multivariate_normal(np.zeros(3),Z["mid"],n)[:,None]+e
def load(W,s):
    if s=="locus-cut": P=np.load(W+"/locus.npz")["P"].astype(float); return P[np.concatenate([np.arange(t,t+1500) for t in np.linspace(0,len(P)-1500,10).astype(int)])]
    if s[:2]=="v-": return np.load(f"{W}/{s}.npz")["P"].astype(float)
    if s=="locus-late": return np.load(W+"/late.npz")["P"].astype(float)
    if s=="locus": return np.load(W+"/locus.npz")["P"].astype(float)
    return control(W,s)
def turn(w):
    t=np.linalg.norm(w); k=w/max(t,1e-12); K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
def put(m,p,D): return ((m-79.055)@turn(p[4:7]/79.)+79.055-p[:3])/(158.11+p[3])*2**D           # p: three shifts, change of side, three turns, all in levels
def fit(m,R,D,seed=0,n=400,side=1.6):
    N=len(m); L=1000 if N>50000 else 250; T=np.linspace(0,N-L,20).astype(int); s=np.concatenate([m[t:t+L] for t in T]); r=np.random.default_rng(seed); f=lambda p:rule.chain(put(s,p,D),R,1.,1,1)[1]/len(s)
    p=np.zeros(7); b=f(p); w=1.
    for k in range(n):
        q=p+r.normal(0,w,7)*(r.random(7)<.4); q[3]=np.clip(q[3],-2*side,2*side); v=f(q)
        if v>b: b,p=v,q; w=min(w*1.4,1.5)
        else: w=max(w*.96,.02)
    return p,b,T
if __name__=="__main__":
    W,s,D=sys.argv[1],sys.argv[2],int(sys.argv[3]); X=load(W,s); m=X.mean(1); r=np.random.default_rng(1)
    if s[:5]!="locus" : m=m+r.normal(0,.3,3)                                      # the control's grid must be found too
    for nm in sys.argv[4:]:
        t=time.time(); mm=m; base=nm
        if nm=="shuffled 64": base="remesh"; k=np.arange(len(m)); mm=m[np.lexsort((r.random(len(m)),k//64))]
        if nm=="shuffled": base="remesh"; mm=m[r.permutation(len(m))]
        R=rule.rule(base,D); p,b,T=fit(mm,R,D); u=put(mm,p,D); e,_=rule.chain(u,R,1.,0,1); test=np.ones(len(m),bool); [test.__setitem__(slice(a,a+(1000 if len(m)>50000 else 250)),False) for a in T]
        c,h=rule.closure(e,2**D); np.savez("%s/%s-%d-%s.npz"%(W,s,D,nm.replace(" ","-")),p=p,e=e); d=u[e>=0]-np.stack(np.unravel_index(e[e>=0],(3,)+(2**D,)*3)[1:],1)-.5*np.eye(3)[e[e>=0]//(2**D)**3]
        print("%-14s depth %d %-12s fit %.4f | placed %.4f of %d | even squares %.3f %s | distance %.3f boxes | grid %s | %.0fs"%(s,D,nm,b,(e[test]>=0).mean(),test.sum(),c,h[1:].tolist(),np.sqrt((d**2).sum(1).mean()),p.round(2).tolist(),time.time()-t),flush=True)
