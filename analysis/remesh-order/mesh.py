"""B2: put every face on its grid edge by its corners, faces that meet in a box sharing one corner; then closure.  nice PYTHON -B analysis/remesh-order/mesh.py WORK SHAPE RULE..."""
import sys, time; sys.path[:0]=["analysis/remesh-order"]
import numpy as np, numba as nb, fit, rule; from corners import NODE, LIST
OFF=np.array([[NODE[d][LIST[s]] for s in (0,1)] for d in range(3)]).astype(np.int64)      # axis, side, corner -> box, from the edge's lower end
@nb.njit
def place(c,m,R,S,N,old,OFF,T,k0,tol):
    """best rising chain; weight of a face on an edge = 1 - (sum of squared distances of its corners to the boxes' corners) / T"""
    n=R.shape[1]; L=len(m); Z=n*n*n*3+2; tv=np.zeros(Z); ti=np.full(Z,-1,np.int64); ce=np.empty(L*50,np.int64); cp=np.empty(L*50,np.int64); cg=np.empty(L*50,np.int64); u=0
    ks=np.empty(160,np.int64); vs=np.empty(160); es=np.empty(160,np.int64); bv=np.empty(160); bp=np.empty(160,np.int64); lo=np.empty(3,np.int64); hi=np.empty(3,np.int64)
    for i in range(L):
        k=0; b=np.full((4,3),-9,np.int64)
        if old[i]>=0:
            q=old[i]; s=q%2; q//=2; z=q%n; q//=n; y=q%n; q//=n; x=q%n; d=q//n
            for j in range(4): b[j,0]=x+OFF[d,s,j,0]; b[j,1]=y+OFF[d,s,j,1]; b[j,2]=z+OFF[d,s,j,2]
        for d in range(3):
            for a in range(3): o=m[i,a]-(.5 if a==d else 0.); lo[a]=max(1 if a!=d else 0,int(np.ceil(o-tol))); hi[a]=min(n-1,int(np.floor(o+tol)))
            for x in range(lo[0],hi[0]+1):
                for y in range(lo[1],hi[1]+1):
                    for z in range(lo[2],hi[2]+1):
                        r=R[d,x,y,z]
                        if r<0: continue
                        for s in range(2):
                            e=0.
                            for j in range(4):
                                X=x+OFF[d,s,j,0]; Y=y+OFF[d,s,j,1]; Q=z+OFF[d,s,j,2]; own=0
                                for t in range(4):
                                    if b[t,0]==X and b[t,1]==Y and b[t,2]==Q: own=1; w=t
                                nn=N[X,Y,Q]-own+k0
                                for a in range(3):
                                    ct=(X,Y,Q)[a]+.5; v=(S[X,Y,Q,a]-(c[i,w,a] if own else 0.)+k0*ct)/nn; e+=(c[i,j,a]-v)**2
                            if e<T and k<160: ks[k]=r; vs[k]=1-e/T; es[k]=(((d*n+x)*n+y)*n+z)*2+s; k+=1
        for j in range(k):
            g=0.; q=-1; r=ks[j]
            while r>0:
                if tv[r]>g: g=tv[r]; q=ti[r]
                r-=r&-r
            bv[j]=g+vs[j]; bp[j]=q
        for j in range(k):
            ce[u]=es[j]; cp[u]=bp[j]; cg[u]=i; r=ks[j]+1
            while r<Z:
                if tv[r]<bv[j]: tv[r]=bv[j]; ti[r]=u
                r+=r&-r
            u+=1
    out=np.full(L,-1,np.int64); g=0.; q=-1; r=Z-1
    while r>0:
        if tv[r]>g: g=tv[r]; q=ti[r]
        r-=r&-r
    while q>=0: out[cg[q]]=ce[q]; q=cp[q]
    return out,g
def boxes(e,n):
    """axis, side and the four boxes of placed faces"""
    q=e//2; d,x,y,z=np.unravel_index(q,(3,n,n,n)); return d,e%2,np.stack([x,y,z],1)[:,None]+OFF[d,e%2]
def means(c,e,n):
    ok=e>=0; b=boxes(e[ok],n)[2].reshape(-1,3); S=np.zeros((n,n,n,3)); N=np.zeros((n,n,n)); np.add.at(S,tuple(b.T),c[ok].reshape(-1,3)); np.add.at(N,tuple(b.T),1.); return S,N
def signs(e,n):
    """is the grid's inside/outside consistent? share of small squares that are even, and of those whose sides also agree"""
    return rule.closure(np.where(e>=0,e//2,-1),n)
def solve(X,p,R,D=7,T=(6.,5.,4.,4.,4.,4.),k0=.5,say=None):
    n=2**D; c=((X-79.055)@fit.turn(p[4:7]/79.)+79.055-p[:3])/(158.11+p[3])*n; m=c.mean(1); e=np.full(len(c),-1); S=np.zeros((n,n,n,3)); N=np.zeros((n,n,n))
    for i,t in enumerate(T):
        e,g=place(c,m,R,S,N,e,OFF,t,k0 if i else 1.,1.3); S,N=means(c,e,n); q,h=signs(e,n)
        if say: print("   %s round %d: placed %.4f, total %.4f, even squares %.4f %s"%(say,i+1,(e>=0).mean(),g/len(c),q,h[1:].tolist()),flush=True)
    return c,e,S,N
if __name__=="__main__":
    W,s=sys.argv[1:3]; X=fit.load(W,s); r=np.random.default_rng(1)
    if s[:5]!="locus": X=X+r.normal(0,.3,3)
    for nm in sys.argv[3:]:
        t=time.time(); R=rule.rule("remesh" if nm=="loose" else nm,7); f="%s/%s-7-%s.npz"%(W,s,(("remesh" if nm=="loose" else nm)).replace(" ","-")); p=np.load(f)["p"]; Y=X+(r.uniform(-.5,.5,(len(X),1,3))*fit.H if nm=="loose" else 0)
        c,e,S,N=solve(Y,p,R,say=s+" "+nm); np.savez("%s/mesh-%s-%s.npz"%(W,s,nm.replace(" ","-")),e=e,p=p); print("   %.0fs"%(time.time()-t),flush=True)
