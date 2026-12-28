"""The ORDER in which Blender 2.79's Remesh lists corners and faces, written again from its source (intern/dualcon/intern/octree.cpp, v2.79b, GPL).
Not Blender itself. Tables copied from that file. Shapes are given as f(points) < 0 inside."""
import numpy as np
CF=((0,4,0),(1,5,0),(2,6,0),(3,7,0),(0,2,1),(4,6,1),(1,3,1),(5,7,1),(0,1,2),(2,3,2),(4,5,2),(6,7,2))
CE=((0,1,2,3,0),(4,5,6,7,0),(0,4,1,5,1),(2,6,3,7,1),(0,2,4,6,2),(1,3,5,7,2))
FF=(((4,0,0),(5,1,0),(6,2,0),(7,3,0)),((2,0,1),(6,4,1),(3,1,1),(7,5,1)),((1,0,2),(3,2,2),(5,4,2),(7,6,2)))
FE=(((1,4,0,5,1,1),(1,6,2,7,3,1),(0,4,6,0,2,2),(0,5,7,1,3,2)),((0,2,3,0,1,0),(0,6,7,4,5,0),(1,2,0,6,4,2),(1,3,1,7,5,2)),((1,1,0,3,2,0),(1,5,4,7,6,0),(0,1,5,0,4,1),(0,3,7,2,6,1)))
EE=(((3,2,1,0,0),(7,6,5,4,0)),((5,1,4,0,1),(7,3,6,2,1)),((6,4,2,0,2),(7,5,3,1,2)))
ORD=((0,0,1,1),(0,1,0,1))
def rot(ax,deg):
    k=np.array(ax,float); k/=np.linalg.norm(k); t=np.radians(deg); K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
ell=lambda p,c,r:(np.sqrt((((p-np.array(c))/np.array(r))**2).sum(-1))-1)*min(r)
def ball(p): return np.sqrt((p**2).sum(-1))-1
TH=rot((1,.6,.3),27)
def head(p):
    p=p@TH; f=ell(p,(0,0,0),(.75,.7,.85))
    for c,r in (((.8,0,.1),(.35,.12,.3)),((-.8,0,.1),(.35,.12,.3)),((0,-.55,-.35),(.4,.4,.35)),((0,-.6,.35),(.6,.2,.15))): f=np.minimum(f,ell(p,c,r))
    for x in (.28,-.28): f=np.maximum(f,-ell(p,(x,-.7,.12),(.17,.25,.15)))
    return f
def drawing(p):
    q=p@rot((0,0,1),17); a=np.arctan2(q[...,1],q[...,0]); r=np.hypot(q[...,0],q[...,1]); star=np.maximum(r-(.75+.22*np.cos(5*a)),np.abs(q[...,2])-.2)
    bar=np.maximum(np.maximum(np.abs(q[...,0]-.1)-.7,np.abs(q[...,1]+.25)-.12),np.abs(q[...,2]+.25)-.2); return np.maximum(np.minimum(star,bar),-(np.hypot(q[...,0]-.2,q[...,1]-.3)-.17))
SHAPES={"ball":ball,"tilted head":head,"pushed-out drawing":drawing}
def bounds(f):
    g=np.linspace(-1.5,1.5,361); lo=np.full(3,9.); hi=-lo
    for x in g:
        P=np.stack(np.meshgrid([x],g,g,indexing="ij"),-1).reshape(-1,3); P=P[f(P)<0]
        if len(P): lo=np.minimum(lo,P.min(0)); hi=np.maximum(hi,P.max(0))
    return lo,hi
def remesh(f,D,mode,scale=.9,box=None):
    """corners (in the cube's own 0-1 places), quads, both in the order written; and each quad's grid edge"""
    lo,hi=bounds(f) if box is None else box; side=(hi-lo).max()/scale; org=(lo+hi)/2-side/2; n=2**D; w=lambda u:org+u*side
    g=np.arange(n+1)/n; S=np.stack([f(w(np.stack(np.meshgrid([x],g,g,indexing="ij"),-1)))[0]<0 for x in g])
    cor=[(a,b,c) for a in (0,1) for b in (0,1) for c in (0,1)]; cnt=sum(S[a:n+a,b:n+b,c:n+c].astype(int) for a,b,c in cor); leaf=(cnt>0)&(cnt<8)
    lev=[leaf]                                                     # which boxes exist, finest first
    for l in range(D): q=lev[-1]; m=q.shape[0]//2; lev.append(q.reshape(m,2,m,2,m,2).any((1,3,5)))
    # corners: children 0..7 in turn (first direction slowest) = generateMinimizer
    L=np.argwhere(leaf); k=np.zeros(len(L),np.int64)
    for b in range(D-1,-1,-1):
        for a in range(3): k=k*2+(L[:,a]>>b&1)
    L=L[np.argsort(k)]; idx=np.full((n,)*3,-1); idx[tuple(L.T)]=np.arange(len(L))
    if mode=="blocks": V=(L+.5)/n
    else:
        sm=np.zeros((len(L),3)); c=np.zeros(len(L)); A=np.zeros((len(L),3,3)); B=np.zeros((len(L),3)); hits=[]
        for d in range(3):
            o=[z for z in range(3) if z!=d]
            for e in ((0,0),(0,1),(1,0),(1,1)):
                P=L.copy(); P[:,o[0]]+=e[0]; P[:,o[1]]+=e[1]; Q=P.copy(); Q[:,d]+=1; s0,s1=S[tuple(P.T)],S[tuple(Q.T)]; i=np.nonzero(s0!=s1)[0]; a,b=P[i]/n,Q[i]/n
                for _ in range(18): m=(a+b)/2; same=(f(w(m))<0)==s0[i]; a=np.where(same[:,None],m,a); b=np.where(same[:,None],b,m)
                m=(a+b)/2; sm[i]+=m; c[i]+=1; hits.append((i,m))
        V=sm/c[:,None]
        if mode=="sharp":
            for i,m in hits:
                h=1e-4; N=np.stack([f(w(m+h*np.eye(3)[z]))-f(w(m-h*np.eye(3)[z])) for z in range(3)],1); N/=np.linalg.norm(N,axis=1)[:,None]+1e-12; A[i]+=N[:,:,None]*N[:,None,:]; B[i]+=N*((N*(m-V[i])).sum(1)[:,None])
            X=V+np.einsum("nij,nj->ni",np.linalg.pinv(A,rcond=.1,hermitian=True),B); bad=((X<(L-1)/n)|(X>(L+2)/n)).any(1); V=np.where(bad[:,None],V,X)
    quads=[]; edge=[]; bit=[(i>>2&1,i>>1&1,i&1) for i in range(8)]; has=[x.tolist() for x in lev]; sg=S.tolist(); ix=idx.tolist()
    def kid(q,i): b=bit[i]; return (2*q[0]+b[0],2*q[1]+b[1],2*q[2]+b[2])
    def ok(q,h): return has[h][q[0]][q[1]][q[2]]
    def edgep(ns,h,d):
        for q in ns:
            if not ok(q,h): return
        if h==0:
            p=ns[3]; r=list(p); r[d]+=1; s=sg[p[0]][p[1]][p[2]]
            if s==sg[r[0]][r[1]][r[2]]: return
            i=[ix[q[0]][q[1]][q[2]] for q in ns]; r=sg[r[0]][r[1]][r[2]]; quads.append((i[2],i[3],i[1],i[0]) if r else (i[0],i[1],i[3],i[2])); edge.append((*p,d)); return
        for t in EE[d]: edgep([kid(ns[j],t[j]) for j in range(4)],h-1,t[4])
    def facep(a,b,h,d):
        if not(ok(a,h) and ok(b,h)) or h==0: return
        for t in FF[d]: facep(kid(a,t[0]),kid(b,t[1]),h-1,t[2])
        for t in FE[d]: o=ORD[t[0]]; edgep([kid((a,b)[o[j]],t[1+j]) for j in range(4)],h-1,t[5])
    def cellp(q,h):
        if not ok(q,h) or h==0: return
        for i in range(8): cellp(kid(q,i),h-1)
        for t in CF: facep(kid(q,t[0]),kid(q,t[1]),h-1,t[2])
        for t in CE: edgep([kid(q,t[j]) for j in range(4)],h-1,t[4])
    cellp((0,0,0),D); return V,np.array(quads),np.array(edge)
# ---- what the exporters and later steps write
def ply_smooth(V,F): u,i=np.unique(F.ravel(),return_index=True); return V[F.ravel()[np.sort(i)]]
def ply_flat(V,F): return V[F].reshape(-1,3)
def stl(V,F): return V[F[:,[0,1,2,2,3,0]]].reshape(-1,3)
def split(V,F):
    """one Catmull-Clark step"""
    nv=len(V); fc=V[F].mean(1); a=F; b=np.roll(F,-1,1); e=np.sort(np.stack([a,b],-1).reshape(-1,2),1); E,inv,cn=np.unique(e,axis=0,return_inverse=True,return_counts=True); inv=inv.ravel()
    fs=np.zeros((len(E),3)); np.add.at(fs,inv,np.repeat(fc,4,0)); mid=V[E].mean(1); ep=np.where((cn==2)[:,None],(mid+fs/cn[:,None])/2,mid)
    deg=np.bincount(F.ravel(),minlength=nv).astype(float); q=np.zeros((nv,3)); np.add.at(q,F.ravel(),np.repeat(fc,4,0)); r=np.zeros((nv,3)); np.add.at(r,E.ravel(),np.repeat(mid,2,0)); de=np.bincount(E.ravel(),minlength=nv)
    q/=deg[:,None].clip(1); r/=de[:,None].clip(1); m=deg[:,None].clip(3); W=(q+2*r+(m-3)*V)/m
    ei=inv.reshape(-1,4)+nv+len(F); fi=np.arange(len(F))+nv; G=np.stack([np.stack([F[:,s],ei[:,s],fi,ei[:,s-1]],1) for s in range(4)],1).reshape(-1,4); return np.r_[W,fc,ep],G
def subsurf(V,F,n):
    """Blender's order of the new points: for each old face its inside points, then the old edges', then the old corners"""
    nf,nv=len(F),len(V); own=np.arange(nf); W,G=V,F; first=None
    for l in range(n):
        W,G=split(W,G); own=np.repeat(own,4)
    lo=np.full(len(W),nf); hi=np.full(len(W),-1); np.minimum.at(lo,G.ravel(),np.repeat(own,4)); np.maximum.at(hi,G.ravel(),np.repeat(own,4))
    kind=np.where(np.arange(len(W))<nv,2,np.where(lo==hi,0,1)); k=np.where(kind==0,lo,0); o=np.lexsort((np.arange(len(W)),k,kind)); return W[o]      # edges: order among them not modelled
def subfaces(V,F,n):
    """after Subdivision the new faces stay with their old face: their centres, and corners by first use (PLY). Order inside one old face simplified"""
    for l in range(n): V,F=split(V,F)
    return V[F].mean(1),ply_smooth(V,F)
def onfaces(V,F,n,seed=0):
    r=np.random.default_rng(seed); T=V[F]; ar=(np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)+np.linalg.norm(np.cross(T[:,2]-T[:,0],T[:,3]-T[:,0]),axis=1))/2
    i=np.sort(np.searchsorted(np.cumsum(ar)/ar.sum(),r.random(n)).clip(0,len(F)-1)); u,v=r.random((2,n,1)); T=T[i]; return (1-u)*(1-v)*T[:,0]+u*(1-v)*T[:,1]+u*v*T[:,2]+(1-u)*v*T[:,3]
