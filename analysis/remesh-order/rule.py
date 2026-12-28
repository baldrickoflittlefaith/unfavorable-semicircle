"""The order of Remesh's faces as a number for every grid edge, from the tables of Blender's octree.cpp, and the longest rising chain of points put on edges. Used by the other scripts."""
import numpy as np, numba as nb
I=lambda *a: np.array(a,np.int64)
CF=I((0,4,0),(1,5,0),(2,6,0),(3,7,0),(0,2,1),(4,6,1),(1,3,1),(5,7,1),(0,1,2),(2,3,2),(4,5,2),(6,7,2))
CE=I((0,1,2,3,0),(4,5,6,7,0),(0,4,1,5,1),(2,6,3,7,1),(0,2,4,6,2),(1,3,5,7,2))
FF=I(((4,0,0),(5,1,0),(6,2,0),(7,3,0)),((2,0,1),(6,4,1),(3,1,1),(7,5,1)),((1,0,2),(3,2,2),(5,4,2),(7,6,2)))
FE=I(((1,4,0,5,1,1),(1,6,2,7,3,1),(0,4,6,0,2,2),(0,5,7,1,3,2)),((0,2,3,0,1,0),(0,6,7,4,5,0),(1,2,0,6,4,2),(1,3,1,7,5,2)),((1,1,0,3,2,0),(1,5,4,7,6,0),(0,1,5,0,4,1),(0,3,7,2,6,1)))
EE=I(((3,2,1,0,0),(7,6,5,4,0)),((5,1,4,0,1),(7,3,6,2,1)),((6,4,2,0,2),(7,5,3,1,2))); ORD=I((0,0,1,1),(0,1,0,1))
@nb.njit
def kid(q,i): return np.array([2*q[0]+(i>>2&1),2*q[1]+(i>>1&1),2*q[2]+(i&1)])
@nb.njit
def edgep(q,h,d,R,c):
    if h==0: p=q[3]; R[d,p[0],p[1],p[2]]=c[0]; c[0]+=1; return
    for t in range(2):
        z=np.empty((4,3),np.int64)
        for j in range(4): z[j]=kid(q[j],EE[d,t,j])
        edgep(z,h-1,EE[d,t,4],R,c)
@nb.njit
def facep(q,h,d,R,c):
    if h==0: return
    for t in range(4):
        z=np.empty((2,3),np.int64); z[0]=kid(q[0],FF[d,t,0]); z[1]=kid(q[1],FF[d,t,1]); facep(z,h-1,FF[d,t,2],R,c)
    for t in range(4):
        z=np.empty((4,3),np.int64)
        for j in range(4): z[j]=kid(q[ORD[FE[d,t,0],j]],FE[d,t,1+j])
        edgep(z,h-1,FE[d,t,5],R,c)
@nb.njit
def cellp(q,h,R,c,CF,CE):
    if h==0: return
    for i in range(8): cellp(kid(q,i),h-1,R,c,CF,CE)
    for t in range(12):
        z=np.empty((2,3),np.int64); z[0]=kid(q,CF[t,0]); z[1]=kid(q,CF[t,1]); facep(z,h-1,CF[t,2],R,c)
    for t in range(6):
        z=np.empty((4,3),np.int64)
        for j in range(4): z[j]=kid(q,CE[t,j])
        edgep(z,h-1,CE[t,4],R,c)
def remesh(D,cf=CF,ce=CE):
    """rank of the edge that starts at grid corner (x,y,z) and runs along axis d; -1 on the outer walls of the cube"""
    n=2**D; R=np.full((3,n,n,n),-1,np.int32); c=np.zeros(1,np.int64); cellp(np.zeros(3,np.int64),D,R,c,cf,ce); return R
def morton(x,y,z,D): return sum(((x>>b&1)*4+(y>>b&1)*2+(z>>b&1))<<(3*b) for b in range(D))
def rank(k,bad):
    k=np.where(bad,np.iinfo(np.int64).max,k); o=np.argsort(k.ravel(),kind="stable"); R=np.empty(k.size,np.int32); R[o]=np.arange(k.size,dtype=np.int32); R[bad.ravel()]=-1; return R.reshape(k.shape)
def rule(name,D):
    n=2**D; R=remesh(D)
    if name=="remesh": return R
    if name.startswith("planes "):                      # the same tables, but in every box the planes (and lines) across the three axes are called in another order
        p=[int(c) for c in name[7:]]; return remesh(D,np.concatenate([CF[4*a:4*a+4] for a in p]),np.concatenate([CE[2*a:2*a+2] for a in p]))
    d,x,y,z=np.indices(R.shape,dtype=np.int64); s=(x*n+y)*n+z; bad=R<0
    k={"sweep":s*3+d,"morton":morton(x,y,z,D)*3+d,"chunks":(((x>>4)*n+(y>>4))*n+(z>>4))*n**3*3+s*3+d,"axes":d*n**3+s}[name]; return rank(k,bad)
@nb.njit
def chain(m,R,tol,wt,full):
    """longest chain of points on rising edges. m: places in boxes. wt: 0 = count only (ties by distance), 1 = total of 1-d2/3. Returns the edge of each point (-1 = left out)"""
    n=R.shape[1]; N=len(m); T=n*n*n*3+2; tv=np.zeros(T); ti=np.full(T,-1,np.int64); cap=N*30; ce=np.empty(cap,np.int64); cp=np.empty(cap,np.int64); cg=np.empty(cap,np.int64); u=0
    ks=np.empty(64,np.int64); vs=np.empty(64); es=np.empty(64,np.int64); bp=np.empty(64,np.int64); bv=np.empty(64)
    for i in range(N):
        c=0
        for d in range(3):
            lo=np.empty(3,np.int64); hi=np.empty(3,np.int64)
            for a in range(3): o=m[i,a]-(.5 if a==d else 0.); lo[a]=max(0,int(np.ceil(o-tol))); hi[a]=min(n-1,int(np.floor(o+tol)))
            for x in range(lo[0],hi[0]+1):
                for y in range(lo[1],hi[1]+1):
                    for z in range(lo[2],hi[2]+1):
                        k=R[d,x,y,z]
                        if k<0 or c>=64: continue
                        e=(m[i,0]-x-(.5 if d==0 else 0))**2+(m[i,1]-y-(.5 if d==1 else 0))**2+(m[i,2]-z-(.5 if d==2 else 0))**2
                        ks[c]=k; vs[c]=1-e/3 if wt else 1-1e-7*e; es[c]=((d*n+x)*n+y)*n+z; c+=1
        for j in range(c):                              # best chain ending under each rank, before this point is added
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
    return out,b
def closure(e,n):
    """share of the small grid squares touched by a placed edge that have an even number of them"""
    S=np.zeros((3,n+1,n+1,n+1),np.int8); e=e[e>=0]; d,x,y,z=np.unravel_index(e,(3,n,n,n)); S[d,x,y,z]=1; good=tot=0; h=np.zeros(5,int)
    for a,b in ((0,1),(0,2),(1,2)):
        q=S[a]+S[b]; r=[slice(None)]*3; r[b]=slice(1,None); s=[slice(None)]*3; s[b]=slice(0,-1); r2=[slice(None)]*3; r2[a]=slice(1,None); s2=[slice(None)]*3; s2[a]=slice(0,-1)
        c=np.zeros_like(q); c+=q; c[tuple(s)]+=S[a][tuple(r)]; c[tuple(s2)]+=S[b][tuple(r2)]; h+=np.bincount(c.ravel(),minlength=5)[:5]
    return (h[2]+h[4])/h[1:].sum(),h
