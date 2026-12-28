"""Test 5: is DUAL symmetrical, whole, by layers, by pieces, or in its list? Marks in CHECKS.txt.   $P $R/t5_mirror.py solid|pieces|list > $R/t5_*.txt"""
import sys,io,os,contextlib,tempfile,pickle; mode=sys.argv[1]; sys.argv=[sys.argv[0]]; sys.path[:0]=["analysis/rerun-shapes","analysis/slim-model"]; from shapes import *; from lib import *; rng=np.random.default_rng(5)
SMP=lambda V,F,step:(lambda T,lo,hi:cross((T-lo)/step+3,int(np.ceil((hi-lo).max()/step))+7)[0])(V[tri(F)],V.min(0),V.max(0))
@njit(cache=True)
def back(G,X,c,n,o):      # geometry.py of analysis/slim-model, unchanged
    h=0
    for i in range(len(X)):
        d=(X[i,0]-c[0])*n[0]+(X[i,1]-c[1])*n[1]+(X[i,2]-c[2])*n[2]-o; a=int(np.floor(X[i,0]-2*d*n[0]+.5)); b=int(np.floor(X[i,1]-2*d*n[1]+.5)); e=int(np.floor(X[i,2]-2*d*n[2]+.5))
        if 0<=a<G.shape[0] and 0<=b<G.shape[1] and 0<=e<G.shape[2]: h+=G[a,b,e]
    return h
@njit(cache=True,parallel=True)
def planes(G,X,c,N,r):
    v=np.zeros(len(N)); w=np.zeros(len(N))
    for i in prange(len(N)):
        for k in range(-12,13):
            h=back(G,X,c,N[i],k*r); s=h/(2*len(X)-h)
            if s>v[i]: v[i]=s; w[i]=k*r
    return v,w
k=np.arange(4000)+.5; q_=np.arccos(1-2*k/4000); t_=np.pi*(1+5**.5)*k; N2=np.stack([np.cos(t_)*np.sin(q_),np.sin(t_)*np.sin(q_),np.cos(q_)],1); N2=N2[N2[:,2]>0]
def mirror(G,refine=True):
    G=G.astype(np.uint8); X=np.argwhere(G).astype(float); c=X.mean(0); s=X if len(X)<30000 else X[rng.choice(len(X),30000,replace=False)]; r=.5*max(1,G.shape[0]/40); v,w=planes(G,s,c,N2,r); o=np.argsort(-v)[:8]; best=(0,None,0)
    for i in o:
        n,f,z=N2[i],w[i],v[i]
        for step in (.03,.012,.005):
            M=n+rng.normal(0,step,(60,3)); M/=np.linalg.norm(M,axis=1)[:,None]; M=np.r_[n[None],M]
            for d in (-r/2,0,r/2):
                y=np.array([back(G,s,c,m,f+d) for m in M]); y=y/(2*len(s)-y); j=int(y.argmax())
                if y[j]>z: z,n,f=y[j],M[j],f+d
        if z>best[0]: best=(z,n,f)
    return best,np.median(v),np.quantile(v,.95),c
if mode=="solid":
    V,F=mesh("dual")
    for step in (3.,2.):
        G=SMP(V,F,step); b,m,p,c=mirror(G); print(f"DUAL's solid in cubes of {step:.0f}: {int(G.sum())} cubes, best mirror overlap {b[0]:.3f}, normal {b[1].round(2).tolist()}, shift {b[2]*step:.1f} levels | middle of 2,000 directions {m:.3f}, 95% {p:.3f}",flush=True)
        if step==3: G3,B3,C3=G,b,c
    X=np.argwhere(G3); d=(X-C3)@B3[1]-B3[2]
    for side in(1,-1):
        H=X[d*side>=0]; R=H-2*((H-C3)@B3[1]-B3[2])[:,None]*B3[1]; A=np.zeros_like(G3); A[tuple(H.T)]=1; Y=np.rint(R).astype(int); Y=Y[((Y>=0)&(Y<G3.shape[0])).all(1)]; A[tuple(Y.T)]=1; A=ND.binary_closing(np.pad(A,20)); print(f"CONTROL, OURS: one half of DUAL and its mirror image: {mirror(A)[0][0]:.3f}",end="")
        Z=np.argwhere(A); e=(Z-20-C3)@B3[1]-B3[2]
        for cut in(.1,.25): z=Z[e<0]; u=rng.normal(size=3); g=z@u; A2=A.copy(); A2[tuple(z[g>np.quantile(g,1-cut)].T)]=0; print(f"; {cut:.0%} of one side cut away {mirror(A2)[0][0]:.3f}",end="")
        print(flush=True)
    S=pickle.load(open(O+"/slim-model/col.pkl","rb")); D={}; [D.setdefault(s["name"],s) for s in S if s["fill"]!="points" and not s["name"].startswith("project")]; del S; K=list(D.values()); v=[]
    for i in rng.permutation(len(K))[:200]:
        G=grid(K[i]); 
        if G.sum()<2000: continue
        v.append(mirror(G)[0][0])
    v=np.array(v); print(f"MODELS of analysis/slim-model, {len(v)} drawn at random: middle {np.median(v):.3f}, 5% {np.quantile(v,.05):.3f}, 25% {np.quantile(v,.25):.3f}, 95% {np.quantile(v,.95):.3f}; 0.80 or more: {(v>=.8).mean():.2f}; DUAL lies above {(v<B3[0]).mean():.2f} of them")
if mode=="pieces":
    def best2(m):
        "best mirror line and best half turn of an outline, by overlap"
        y,x=np.nonzero(m); P=np.c_[x,y].astype(float)
        if len(P)<60: return None
        f=max(1.,(len(P)/1500)**.5); P=np.unique(np.floor(P/f),axis=0); c=P.mean(0); M=np.zeros(np.ptp(P,0).astype(int)+1,bool); lo=P.min(0); M[tuple((P-lo).astype(int).T)]=1; n=len(P); r=(n/np.pi)**.5
        def ov(Y): q=np.floor(Y-lo+.5).astype(int); ok=((q>=0)&(q<M.shape)).all(1); h=M[tuple(q[ok].T)].sum(); return h/(2*n-h)
        a=max(ov(P-2*(((P-c)@u)-o)[:,None]*u) for t in np.arange(0,np.pi,np.pi/90) for u in [np.array([np.cos(t),np.sin(t)])] for o in np.linspace(-.35*r,.35*r,15)); h=max(ov(2*(c+[dx,dy])-P) for dx in np.linspace(-.35*r,.35*r,11) for dy in np.linspace(-.35*r,.35*r,11)); return a,h
    V,F=mesh("dual"); G=SMP(V,F,1.); lo=V.min(0); biggest=lambda m:(lambda l:l==1+np.argmax(np.bincount(l.ravel())[1:]))(ND.label(m)[0]) if m.any() else m
    S=pickle.load(open(O+"/slim-model/col.pkl.keep","rb")); ref=[]
    for n,V2,F2 in [S[i] for i in rng.permutation(len(S))[:90]]:
        F2=F2[(F2>=0).all(1)&(F2<len(V2)).all(1)]; A=Rotation.random(random_state=len(ref)).as_matrix(); W=V2@A.T
        if not len(F2) or np.ptp(W,0).max()<=0: continue
        g=SMP(W/np.ptp(W[np.unique(F2)],0).max()*90,F2,1.)
        for z in (30,45,60): 
            m=biggest(g[:,:,min(z,g.shape[2]-1)])
            if m.sum()>150: r=best2(m); ref.append(r)
    ref=np.array(ref); lim=np.quantile(ref,.95,0); print(f"OUTLINES to compare with, cut from {len(ref)} random sections of other models: best mirror middle {np.median(ref[:,0]):.2f}, 95% {lim[0]:.2f}; half turn middle {np.median(ref[:,1]):.2f}, 95% {lim[1]:.2f}",flush=True)
    for z in (16,37,59,88):
        m=G[:,:,int(round(z-lo[2]))+3]
        for nm,q in (("whole section",m),("largest part",biggest(m))): r=best2(q); print(f"layer at blue {z}, {nm}: {int(q.sum())} square levels, mirror {r[0]:.2f}, half turn {r[1]:.2f}{'  SYMMETRIC' if max(r)>=.8 else ''}",flush=True)
    sys.path[:0]=["analysis/dual-raw","analysis/shape-views"]; sys.modules.pop("shapes",None); sys.argv=["pieces.py","raw",tempfile.mkdtemp()]; sp={"__name__":"pieces"}
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(open("analysis/dual-raw/pieces.py").read(),"pieces.py","exec"),sp)
    for i,r in enumerate(sorted(sp["rows"],key=lambda r:r[3])):
        m=sp["V"][r[0]]; q=best2(ND.zoom(m.astype(float),(1/1.2319,1/1.2143),order=1)>.5); print(f"piece {i+1}: {int(m.sum())} places, "+("too small" if q is None else f"mirror {q[0]:.2f}, half turn {q[1]:.2f}{'  SYMMETRIC' if max(q)>=.8 else ''}{' and above 95% of other outlines' if q[0]>lim[0] or q[1]>lim[1] else ''}"),flush=True)
if mode=="list":
    sys.path[:0]=["analysis/turned-shapes","analysis/point-order"]; import importlib.util as U; sp=U.spec_from_file_location("tc","analysis/turned-shapes/common.py"); tc=U.module_from_spec(sp); sp.loader.exec_module(tc); fit=tc.fit
    def scan(M,name,quiet=False):
        n=len(M); r=[("n - k",fit(M,M[::-1])["held"])]
        for s in range(1,60): j=n*s//64; r.append((f"k + {s}/64 n",fit(M[:n-j],M[j:])["held"])); r.append((f"{s}/64 n - k",fit(M[:n-j],M[:n-j][::-1])["held"]))
        g=dict(r); b=max(r,key=lambda x:x[1]); not quiet and print(f"{name}: k against n - k {g['n - k']:.3f}, against k + n/2 {g['k + 32/64 n']:.3f}, best of {len(r)}: {b[1]:.3f} ({b[0]})",flush=True); return g["n - k"],g["k + 32/64 n"],b[1]
    P=shape("dual-points").reshape(-1,3,3).mean(1); scan(P,"DUAL, 197,120 triangles"); scan(P[:195300],"DUAL, the eight boxes only")
    X=rd("one-offs/stem"); m=X[:len(X)//6*6].reshape(-1,6,3).mean(1); print("CONTROL, known: STEM's second round against its first %.3f, third %.3f"%tuple(fit(m[:49032],m[k*49032:(k+1)*49032])["held"] for k in(1,2)))
    a=X[:49032*6].reshape(-1,6,3).mean(1); y=np.concatenate([a,(a@np.diag([-1,1,1.]))@Rotation.random(random_state=1).as_matrix().T]); scan(y,"CONTROL, OURS: a list followed by its mirror image"); y[len(a):]=y[len(a):][::-1]; scan(y,"CONTROL, OURS: a list followed by its mirror image backwards")
    a_=sys.argv; sys.argv=["x"]; from faces import morton
    S=pickle.load(open(O+"/slim-model/col.pkl.keep","rb")); v=[]
    for n,V2,F2 in [S[i] for i in rng.permutation(len(S))[:40]]:
        F2=F2[(F2>=0).all(1)&(F2<len(V2)).all(1)]; q=on(V2.astype(float),F2,50000,rng); q=(q-(q.min(0)+q.max(0))/2)/np.ptp(q,0).max()*.9+.5; v.append(scan(q[np.argsort(morton(q,8),kind="stable")]*250,n,True))
    v=np.array(v); print("40 MODELS put in the same box order by us, middle and highest: n - k %.3f %.3f | k + n/2 %.3f %.3f | best %.3f %.3f"%tuple(x for c in v.T for x in(np.median(c),c.max())))
