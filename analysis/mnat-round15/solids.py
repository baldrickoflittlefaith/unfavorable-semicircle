"""POINT and DUAL: one object, or parts of one?   PY -B analysis/mnat-round15/solids.py > analysis/mnat-round15/solids.txt     (numpy, scipy, torch with a graphics card; marks in CHECKS.txt, 1)"""
import sys,time,numpy as np,torch; from scipy import ndimage as nd; from scipy.spatial import cKDTree; from scipy.spatial.transform import Rotation as Rot
sys.path.insert(0,"analysis/dual-page"); from skin import nets,points as dualpoints
D="cuda"; torch.set_num_threads(1); H=7.; N=42; Q=60; SOFT=.16; V_="viewer/composites/"; rd=lambda p:np.fromfile(V_+p+".rgb",np.uint8).reshape(-1,3).astype(float)
def even(P,c=2.,least=1):
    "one point a box: the mean of the points in it"
    k=np.floor((P-P.min(0))/c).astype(np.int64)@[1,4000,16000000]; u,i,n=np.unique(k,return_inverse=True,return_counts=True); i=i.ravel(); Q=np.stack([np.bincount(i,P[:,a])/n for a in range(3)],1); return Q[n>=least]
def on(V,F,n,rng):
    F=np.asarray(F); T=V[np.concatenate([F[:,[0,k,k+1]] for k in range(1,F.shape[1]-1)])]; a=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); q=T[rng.choice(len(T),n,p=a/a.sum())]; u,v=np.sort(rng.random((2,n)),0); return q[:,0]*u[:,None]+q[:,1]*(v-u)[:,None]+q[:,2]*(1-v)[:,None]
def cc(V,F):
    "one division by Catmull and Clark's rule, closed surface of four-cornered faces"
    n=len(V); C=V[F].mean(1); E=np.stack([F,np.roll(F,-1,1)],2).reshape(-1,2); e,i=np.unique(np.sort(E,1),axis=0,return_inverse=True); i=i.ravel(); f=np.repeat(np.arange(len(F)),4); m=np.bincount(i)
    S=np.stack([np.bincount(i,C[f,a]) for a in range(3)],1)/m[:,None]; M=V[e].mean(1); W=np.where((m==2)[:,None],(M+S)/2,M); k=np.bincount(F.ravel(),minlength=n); Q=np.stack([np.bincount(F.ravel(),np.repeat(C[:,a],4),n) for a in range(3)],1)/np.maximum(k,1)[:,None]
    ke=np.bincount(e.ravel(),minlength=n); R=np.stack([np.bincount(e.ravel(),np.repeat(M[:,a],2),n) for a in range(3)],1)/np.maximum(ke,1)[:,None]; kk=np.maximum(ke,3)[:,None]; X=(Q+2*R+(kk-3)*V)/kk
    i=i.reshape(-1,4); a=np.arange(len(F))+n+len(e); return np.r_[X,W,C],np.concatenate([np.stack([F[:,j],n+i[:,j],a,n+i[:,j-1]],1) for j in range(4)])
def obj(p):
    V,F=[],[]
    for l in open(p):
        if l[:2]=="v ": V.append([float(x) for x in l.split()[1:4]])
        elif l[:2]=="f ": F.append([int(x.split("/")[0])-1 for x in l.split()[1:]])
    F=[f[:3]+[f[3] if len(f)>3 else f[2]] for f in F]; return np.array(V),np.array(F)
def fields(seed,kind):
    "OURS, unrelated: 'shell' half a ball with bumps and holes; 'relief' random flat pieces in layers"
    r=np.random.default_rng(seed); n=96; g=np.stack(np.meshgrid(*[np.linspace(-1.15,1.15,n)]*3,indexing="ij")); s=lambda q:(lambda x:x/x.std())(nd.gaussian_filter(r.normal(size=(n,)*3),q))
    if kind=="shell": d=np.sqrt((g**2).sum(0)); X=.045-np.abs(d-.85-.10*s(9)-.03*s(4)); X=np.minimum(X,.25*(s(7)+1.1)*.3); X=np.minimum(X,g[2]+.05+.1*s(10))
    else:
        X=np.full((n,)*3,-1.)
        for _ in range(14):
            k=r.integers(3,8); a=np.sort(r.random(k))*2*np.pi; c=r.uniform(-.55,.55,2); q=c+np.stack([np.cos(a),np.sin(a)],1)*r.uniform(.2,.6,(k,1)); from matplotlib.path import Path; m=Path(q).contains_points(np.stack([g[0,:,:,0].ravel(),g[1,:,:,0].ravel()],1)).reshape(n,n); z0,z1=np.sort(r.choice([-.5,-.27,-.05,.2,.45],2,replace=False)); m3=m[:,:,None]&(g[2]>z0)&(g[2]<z1); X[m3]=1
        X=nd.gaussian_filter(X,1.2)+.35
    X=np.pad(X,2,constant_values=-1); X[X==0]=1e-6; V,F=nets(X,np.zeros(3),1.); return on(V,F,150000,r)
def fit(P,half): lo,hi=np.quantile(P,.001,0),np.quantile(P,.999,0); return (P-(lo+hi)/2)*half/((hi-lo).max()/2)
def load():
    r=np.random.default_rng(0); V,F=obj("analysis/point-page/point-surface.obj"); V,F=cc(*cc(V,F)); S=dict(POINT=on(V,F,400000,r)); S["DUAL"]=dualpoints(); U={}
    for n,p in(("CULLET","analysis/cullet-shape/cullet.obj"),("FOND","analysis/mnat-repo/solids/fond-surface.obj")): U[n]=on(*obj(p),200000,r)
    W=np.loadtxt("analysis/slim-mesh/corners-smoothed.csv",delimiter=",",skiprows=1)[:,1:]; U["SLIM"]=on(W,np.loadtxt("analysis/slim-mesh/squares.csv",delimiter=",",skiprows=1,dtype=int)[:,1:],200000,r)
    U["STEM"]=rd("one-offs/stem"); U["DIAGONAL"]=rd("one-offs/diagonal"); B=np.concatenate([rd(f"series/breadth-{i}") for i in(0,1)]); B=B[int(len(B)*.164):]; U["BREADTH"]=B[B.max(1)>6]; U["LOCUS"]=rd("series/locus-0"); U["FEND"]=np.concatenate([rd(f"series/fend-{i}") for i in range(20)])[58900:]
    for n in("STEM","DIAGONAL","BREADTH","LOCUS","FEND"): U[n]=even(U[n],3.,4)
    for i in range(6): U[f"shell {i+1}"]=fields(100+i,"shell"); U[f"relief {i+1}"]=fields(200+i,"relief")
    return S,U
def turns(n):
    "evenly spread turns (super-Fibonacci spirals)"
    i=np.arange(n)+.5; a,b=2**.5,1.533751168755204288118041; s=i/n; R,r=np.sqrt(s),np.sqrt(1-s); x,y=2*np.pi*i/a,2*np.pi*i/b; return Rot.from_quat(np.stack([r*np.sin(x),r*np.cos(x),R*np.sin(y),R*np.cos(y)],1)).as_matrix()
TURN=turns(1200); RM=torch.tensor(np.concatenate([TURN,TURN*np.array([1,1,-1.])]),dtype=torch.float32,device=D)     # piece -> target; second half mirrored
def far(P,org,n,h):
    "distance to the surface at every place of a grid"
    g=np.stack(np.meshgrid(*[org[a]+np.arange(n)*h for a in range(3)],indexing="ij"),-1).reshape(-1,3); return np.minimum(cKDTree(P).query(g)[0],999).reshape((n,)*3).astype(np.float32)
class Shape:
    def __init__(s,P): s.P=even(P); s.sp={}
    def at(s,st):
        "stretched along blue; field and tree"
        if st not in s.sp:
            P=s.P*[1,1,st]; c=(P.max(0)+P.min(0))/2; o=c-(N-1)/2*H; s.sp[st]=(P,cKDTree(P),o,torch.tensor(far(P,o,N,H),device=D))
        return s.sp[st]
class Piece:
    def __init__(s,P,c,r): s.P=P[((P-c)**2).sum(1)<r*r]-c; s.all=P-c; s.r=r
def coarse(A,B,sizes,stretch,keep=3):
    L=torch.fft.rfftn; out=[]
    for z in sizes:
        r=A.r*z; m=min(int(np.ceil(r/H))+1,N//2-1); k=2*m+1; q=33; sg=SOFT*r; T=torch.exp(-torch.tensor(far(A.P*z,[-r*1.05]*3,q,2.1*r/(q-1)),device=D)**2/2/sg**2)[None,None]
        x=torch.arange(-m,m+1,device=D,dtype=torch.float32)*H; G=torch.stack(torch.meshgrid(x,x,x,indexing="ij"),-1).reshape(-1,3); ball=((G**2).sum(1)<r*r).float().reshape(k,k,k)
        for st in stretch:
            f=torch.exp(-B.at(st)[3]**2/2/sg**2); Ff=L(f,s=(Q,)*3); E=torch.fft.irfftn(L(f*f,s=(Q,)*3)*L(ball,s=(Q,)*3).conj(),s=(Q,)*3); 
            for b in range(0,len(RM),100):
                R=RM[b:b+100]; w=torch.einsum("pj,bjk->bpk",G,R)/(1.05*r); v=torch.nn.functional.grid_sample(T.expand(len(R),1,q,q,q),w.flip(-1).reshape(len(R),k,k,k,3),align_corners=True)[:,0]*ball; ea=(v*v).sum((1,2,3))
                c=torch.fft.irfftn(Ff*L(v,s=(Q,)*3).conj(),s=(Q,)*3)/torch.sqrt(ea[:,None,None,None]*E.clamp_min(ea.min()*.3)); c=c.reshape(len(R),-1); s,i=c.max(1); out.append(torch.stack([s,torch.arange(b,b+len(R),device=D).float(),i.float(),torch.full_like(s,z),torch.full_like(s,st),torch.full_like(s,float(m))],1))
    o=torch.cat(out).cpu().numpy(); o=o[np.argsort(-o[:,0])]; res=[]; cnt={}
    for s,ri,i,z,st,m in np.concatenate([o[(o[:,3]==a)&(o[:,4]==b)][:300] for a in np.unique(o[:,3]) for b in np.unique(o[:,4])]):
        if cnt.get((z,st),0)>=keep: continue
        R=RM[int(ri)].cpu().numpy(); j=np.array(np.unravel_index(int(i),(Q,)*3)); j=np.where(j>=N,j-Q,j); t=B.at(st)[2]+(j+m)*H; p=(s,R,t,z,st)
        if all(q[4]!=st or q[3]!=z or np.linalg.norm(q[2]-t)>.3*A.r*z or np.trace(q[1].T@R)<2.4 for q in res): res.append(p); cnt[z,st]=cnt.get((z,st),0)+1
    return res
def score(A,M,t,P,tree):
    r=A.r*abs(np.linalg.det(M))**(1/3); tol=.06*r; X=A.S@M.T+t; a=(tree.query(X,distance_upper_bound=tol)[0]<tol).mean(); Y=P[tree.query_ball_point(t,r*1.6)]; Y=Y[::max(1,len(Y)//6000)]; Y=(Y-t)@np.linalg.inv(M).T; j=(Y**2).sum(1)<(.95*A.r)**2
    return 0. if j.sum()<30 else min(a,(A.tree.query(Y[j],distance_upper_bound=.06*A.r)[0]<.06*A.r).mean())
def fine(A,B,c):
    if not hasattr(A,"tree"): A.tree=cKDTree(A.all); A.S=A.P[np.random.default_rng(1).permutation(len(A.P))[:2500]]
    best=(0.,); rng=np.random.default_rng(0); S=A.P[rng.permutation(len(A.P))[:1500]]
    for s,R,t0,z,st in c:
        P,tree,_,_=B.at(st); M,t=R*z,t0.copy()
        for turn in(0,1):                       # 0: turn, size, position;  1: any straight change
            for it in range(18 if turn==0 else 14):
                X=S@M.T+t; lim=max(.35*.85**it,.08)*A.r*z; d,i=tree.query(X,distance_upper_bound=lim); k=d<lim
                if k.sum()<60: break
                p,q=S[k],P[i[k]]; pc,qc=p.mean(0),q.mean(0)
                if turn==0: C=(q-qc).T@(p-pc); u,w,v=np.linalg.svd(C); f=np.linalg.det(R)>0; e=np.array([1,1,1. if (np.linalg.det(u@v)>0)==f else -1]); R2=u*e@v; z2=(w*e).sum()/((p-pc)**2).sum(); M=R2*np.clip(z2,.45,2.2)
                else:
                    M2=np.linalg.lstsq(p-pc,q-qc,rcond=None)[0].T; w=np.linalg.svd(M2)[1]
                    if w[0]/w[2]>1.6: break
                    M=M2
                t=qc-M@pc
            v=score(A,M,t,P,tree)
            if v>best[0]: W=np.linalg.svd(M)[1]; best=(v,round(abs(np.linalg.det(M))**(1/3),2),st,round(W[0]/W[2],2),"mirrored" if np.linalg.det(M)<0 else "plain",round(s,3))
    return tuple(float(x) if not isinstance(x,str) else x for x in best)
SZ=[.58*1.2**i for i in range(7)]; WZ=[.7*1.19**i for i in range(5)]; ST=(.67,1.,1.5)
def pieces(P):
    from scipy.cluster.vq import kmeans2
    c=kmeans2(P,8,minit="++",seed=3)[0]; return [Piece(P,q,50.) for q in c]+[Piece(P,(P.max(0)+P.min(0))/2,np.linalg.norm(P-(P.max(0)+P.min(0))/2,axis=1).max()*1.02)]
def match(As,B): return [fine(A,B,coarse(A,B,SZ if i<8 else WZ,ST)) for i,A in enumerate(As)]
def known(P,U,i,box,half):
    r=np.random.default_rng(1000+i); Q=even(P); d=r.normal(size=3); d/=np.linalg.norm(d); h=Q@d; keep=Q[h<np.median(h)]; keep=even(keep,box); keep=keep+r.normal(0,1,keep.shape); keep=even(np.repeat(keep,40,0)+r.normal(0,box/2.5,(len(keep)*40,3))*.6,2.)
    R=Rot.random(random_state=i).as_matrix()@np.diag([1,1,-1 if i%2 else 1]); z=r.uniform(.6,1.7); X=(keep-keep.mean(0))@R.T*z*[1,1,(r.choice([.7,1.4]) if i%4>1 else 1.)]; n=list(U)[i%len(U)]; Y=even(fit(U[n],half)); h=Y@d; Y=Y[h<np.quantile(h,.4)]; Y=Y-Y.mean(0)+r.normal(size=3)*10+np.array([1,0,0])*(np.abs(X[:,0]).max()+20); return np.r_[X,Y],z
if __name__=="__main__":
    S,U=load(); half=dict(POINT=113.,DUAL=100.); rows={}
    for own,other in(("POINT","DUAL"),("DUAL","POINT")):
        t=time.time(); As=pieces(even(S[own])); print(f"\n{own}: pieces of {[len(a.P) for a in As[:8]]} points, whole {len(As[8].P)}",flush=True); T={}
        for n in[other]+list(U): T[n]=match(As,Shape(S[n] if n==other else fit(U[n],half[own]))); print(f"  in {n:10s}"," ".join(f"{x[0]:.2f}" for x in T[n]),"| best",max(T[n][:8]),"| whole",T[n][8],f"{time.time()-t:.0f} s",flush=True)
        K=[]
        for i in range(20 if own=="POINT" else 10):
            X,z=known(S[own],U,i,5. if own=="POINT" else 7.,half[own]); m=match(As[:8],Shape(X)); K.append(m); print(f"  known {i:2d} size {z:.2f}"," ".join(f"{x[0]:.2f}" for x in m),"| best",max(m),flush=True)
        a=np.array([[x[0] for x in T[n]] for n in U]); mid=np.median(a,0); lead=lambda m:max(x[0]-c for x,c in zip(m[:8],mid)); u=sorted(((round(lead(T[n]),3),n) for n in U),reverse=True); k=sorted(round(lead(m),3) for m in K)
        print(f"  MEASURE, pieces of {own}: in {other} {lead(T[other]):.3f} | unrelated, highest {u[:4]}, middle {np.median([x[0] for x in u]):.3f} | known cases above every unrelated shape {sum(x>u[0][0] for x in k)} of {len(k)}, lowest quarter {k[:len(k)//4+1]}, all {k}")
        w=sorted(((round(T[n][8][0],3),n) for n in U),reverse=True); print(f"  WHOLE: in {other} {T[other][8][0]:.3f} | unrelated {w[:4]}, middle {np.median([x[0] for x in w]):.3f}",flush=True)
