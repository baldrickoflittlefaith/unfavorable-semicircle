"""D: find the solid behind the list, test it on groups held out, and write it for Blender.  nice PYTHON -B analysis/remesh-order/solid.py WORK SHAPE RULE..."""
import sys, time; sys.path[:0]=["analysis/remesh-order"]
import numpy as np, numba as nb, fit, rule
n=128
@nb.njit
def seed(k): np.random.seed(k)
@nb.njit
def chain(m,R,F,tol,sig,lam):
    """longest chain by weight 1 - d2/3 + lam where the solid F has a face; as rule.chain"""
    N=len(m); T=n*n*n*3+2; tv=np.zeros(T); ti=np.full(T,-1,np.int64); ce=np.empty(N*30,np.int64); cp=np.empty(N*30,np.int64); cg=np.empty(N*30,np.int64); u=0; ks=np.empty(64,np.int64); vs=np.empty(64); es=np.empty(64,np.int64); bv=np.empty(64); bp=np.empty(64,np.int64); lo=np.empty(3,np.int64); hi=np.empty(3,np.int64)
    for i in range(N):
        c=0
        for d in range(3):
            for a in range(3): o=m[i,a]-(.5 if a==d else 0.); lo[a]=max(0,int(np.ceil(o-tol))); hi[a]=min(n-1,int(np.floor(o+tol)))
            for x in range(lo[0],hi[0]+1):
                for y in range(lo[1],hi[1]+1):
                    for z in range(lo[2],hi[2]+1):
                        k=R[d,x,y,z]
                        if k<0 or c>=64: continue
                        e=(m[i,0]-x-(.5 if d==0 else 0))**2+(m[i,1]-y-(.5 if d==1 else 0))**2+(m[i,2]-z-(.5 if d==2 else 0))**2; ks[c]=k; vs[c]=1-e/sig+lam*F[d,x,y,z]; es[c]=((d*n+x)*n+y)*n+z; c+=1
        for j in range(c):
            b=0.; q=-1; k=ks[j]
            while k>0:
                if tv[k]>b: b=tv[k]; q=ti[k]
                k-=k&-k
            bv[j]=b+vs[j]; bp[j]=q
        for j in range(c):
            ce[u]=es[j]; cp[u]=bp[j]; cg[u]=i; k=ks[j]+1
            while k<T:
                if tv[k]<bv[j]: tv[k]=bv[j]; ti[k]=u
                k+=k&-k
            u+=1
    out=np.full(N,-1,np.int64); b=0.; q=-1; k=T-1
    while k>0:
        if tv[k]>b: b=tv[k]; q=ti[k]
        k-=k&-k
    while q>=0: out[cg[q]]=ce[q]; q=cp[q]
    return out
@nb.njit
def anneal(S,J,act,temps):
    """J[d,x,y,z] > 0: a face is wanted on that edge. S = -1 / 1"""
    for t in temps:
        for h in range(len(act)):
            x,y,z=act[h]; f=0.
            if x+1<=n-1 or x<n: f+=J[0,x,y,z]*S[x+1,y,z]+J[1,x,y,z]*S[x,y+1,z]+J[2,x,y,z]*S[x,y,z+1]
            if x>0: f+=J[0,x-1,y,z]*S[x-1,y,z]
            if y>0: f+=J[1,x,y-1,z]*S[x,y-1,z]
            if z>0: f+=J[2,x,y,z-1]*S[x,y,z-1]
            dE=-2*S[x,y,z]*f                                   # energy = sum J s s; flipping changes it by this
            if dE<0 or np.random.random()<np.exp(-dE/t): S[x,y,z]=-S[x,y,z]
def faces(S): F=np.zeros((3,n,n,n),np.int8); s=S[:n,:n,:n]; F[0]=S[1:,:n,:n]!=s; F[1]=S[:n,1:,:n]!=s; F[2]=S[:n,:n,1:]!=s; return F
def solve(m,R,rounds=8,lam=.5,sig=1.2,out=.35,say=""):
    F=np.zeros((3,n,n,n),np.int8); S=-np.ones((n+1,)*3,np.int8); e=chain(m,R,F,1.,3.,0.); W=np.zeros((3,n,n,n),np.float32)
    lo=np.maximum(np.floor(m.min(0)).astype(int)-2,1); hi=np.minimum(np.ceil(m.max(0)).astype(int)+3,n-1); near=np.zeros((n+1,)*3,bool); q=np.round(m).astype(int).clip(2,n-3)
    for a in range(-2,3):
        for b in range(-2,3):
            for c in range(-2,3): near[q[:,0]+a,q[:,1]+b,q[:,2]+c]=True
    act=np.argwhere(near).astype(np.int64); r=np.random.default_rng(0)
    for i in range(rounds):
        J=np.full((3,n,n,n),-out,np.float32); J.reshape(-1)[e[e>=0]]=1.; anneal(S,J,act[r.permutation(len(act))],np.geomspace(2. if i==0 else .7,.15,60)); F=faces(S); e=chain(m,R,F,1.,sig if i else 2.,lam*(1 if i else .6)); on=F.reshape(-1)[e[e>=0]].mean()
        if say and i in (0,rounds-1): print("   %s round %d: placed %.4f; of these on a face of the solid %.4f; faces of the solid %d"%(say,i+1,(e>=0).mean(),on,F.sum()),flush=True)
    return S,F,e
def held(m,h,R,F,e,rng):
    """for each group held out: a face of the solid ranked between its neighbours in the list and within one box? and for the wrong place"""
    keep=np.nonzero(~h)[0]; ran=np.where(e>=0,R.reshape(-1)[e.clip(0)],-1); lo=np.full(len(m),-1); hi=np.full(len(m),2**31-1); lo[keep]=ran; hi[keep]=np.where(ran<0,2**31-1,ran); lo=np.maximum.accumulate(lo); hi=np.minimum.accumulate(hi[::-1])[::-1]; w=np.nonzero(h)[0]; w=w[(w>0)&(w<len(m)-1)]; res=[]
    for wrong in (0,1):
        p=m[w].copy()
        if wrong: v=rng.normal(size=(len(w),3)); v/=np.linalg.norm(v,axis=1)[:,None]; p=(m[w-1]+m[w+1])/2+v*np.linalg.norm(m[w]-(m[w-1]+m[w+1])/2,axis=1)[:,None]
        best=np.full(len(w),9.)
        for d in range(3):
            q=np.floor(p-.5*np.eye(3)[d]).astype(int)
            for a in range(8):
                g=q+[a>>2&1,a>>1&1,a&1]; ok=((g>=1)&(g<n-1)).all(1); g=g.clip(0,n-1); k=R[d][tuple(g.T)]; f=F[d][tuple(g.T)]>0; D=np.linalg.norm(p-g-.5*np.eye(3)[d],axis=1); use=ok&f&(k>lo[w])&(k<hi[w]); best=np.where(use,np.minimum(best,D),best)
        res.append(best)
    return (res[0]<1).mean(),(res[1]<1).mean(),len(w)
def true(W,s):
    P=np.load(f"{W}/{s}.npz")["P"].astype(float); R=rule.remesh(7); e,_=rule.chain(P.mean(1),R,1.,0,1); return e
if __name__=="__main__":
    W,s=sys.argv[1:3]; X=fit.load(W,s); X=X+(np.random.default_rng(1).normal(0,.3,3) if s[:5]!="locus" else 0)
    for nm in sys.argv[3:]:
        t=time.time(); seed(1); R=rule.rule(nm,7); p=np.load("%s/%s-7-%s.npz"%(W,s,nm.replace(" ","-")))["p"]; m=fit.put(X.mean(1),p,7); r=np.random.default_rng(4); h=r.random(len(m))<.1
        S,F,e=solve(m[~h],R,say=s+" "+nm+" 9 in 10"); a,b,k=held(m,h,R,F,e,r); print("   held out: a face where the group says %.4f, at the wrong place %.4f (%d groups)"%(a,b,k),flush=True)
        if nm=="remesh":
            S,F,e=solve(m,R,say=s+" all"); np.savez_compressed(f"{W}/solid-{s}.npz",S=S,e=e,p=p)
            if s[:5]!="locus" and s[:2]!="v-": T=np.zeros(3*n**3,bool); q=true(W,s); T[q[q>=0]]=1; print("   true faces %d: found %.4f of them; false among those of the solid %.4f; groups on their true edge %.4f"%(T.sum(),(F.reshape(-1)>0)[T].mean(),1-T[F.reshape(-1)>0].mean(),(e==q).mean()))
        print("   %.0fs"%(time.time()-t),flush=True)
