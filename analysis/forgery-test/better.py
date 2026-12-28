"""Our best fake of LOCK, with every known tell fixed.  python better.py YUVDIR > better.txt   (scipy, scikit-learn; after precision2.py and lock.py)"""
import sys,os,time,numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from fill import *; from checks import *; import lock2; from PIL import Image
from sklearn.ensemble import RandomForestClassifier
R=H+"/../../"; S=sys.argv[1]; P=np.asarray(Image.open(R+"sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).astype(int)
i=np.floor(np.arange(49342)*19/15+.35).astype(int); kf=np.zeros(62500,bool); kf[i]=1; known=kf.reshape(250,250); phase=(np.arange(62500)%19).reshape(250,250); U=[3,8,12,17]
L=np.load(S+"/lock.npy").astype(float); M=np.array([[65.481,128.553,24.966],[-37.797,-74.203,112.],[112.,-93.786,-18.214]])/255; fwd=lambda c:c@M.T+[16,128,128]; tol=np.array([.508,.92,.94])
rng=np.random.default_rng(7); N=np.load(S+"/nudged.npy").astype(int).copy()
def fine(c,idx): return (np.abs(fwd(c)-L[idx])<=tol).all(1)
g0=np.rint((L[:,0]-16)*255/219).astype(int); dark=N.mean(1)<=40
for d in (0,-1,1):                                       # fix 1: a pure grey if the rounding allows one
    c=np.clip(np.repeat((g0+d)[:,None],3,1),0,255); ok=dark&fine(c,np.arange(len(L)))&(N.max(1)!=N.min(1)); N[ok]=c[ok]
base=np.zeros((62500,3)); base[i]=N; X0=base.reshape(250,250,3)
D=np.load(S+"/lockfills.npy")[4].astype(float); start=np.where(known[...,None],X0,D)
def joint(hue,seed,rounds=6):                            # lock2's joint draw with a weaker tie on hue (fix 3)
    r=np.random.default_rng(seed); X=start.copy(); full=np.ones(known.shape,bool); T=X[known]; kw=dict(max_iter=150,learning_rate=.08,max_leaf_nodes=15,min_samples_leaf=40,l2_regularization=5,early_stopping=False,random_state=0)
    gone=~known; y,x=np.nonzero(gone); part=(np.arange(gone.sum())+r.integers(0,3))%3; rg=lambda v:np.stack([np.sqrt(np.maximum(v.mean(1),0))*3,(v[:,0]-v[:,1])/hue,(v[:,1]-v[:,2])/hue],1); fold=r.integers(0,3,known.sum())
    for _ in range(rounds):
        F=features(X,full); b=F[known]; pk=np.zeros_like(T); ms=[]
        for f in range(3): m=[HistGradientBoostingRegressor(**kw).fit(b[fold!=f],T[fold!=f,c]) for c in range(3)]; pk[fold==f]=np.stack([q.predict(b[fold==f]) for q in m],1); ms.append(m)
        nn=NearestNeighbors(n_neighbors=40).fit(rg(pk))
        for q in range(3):
            F=features(X,full); w=part==q; a=F[y[w],x[w]]; p=np.mean([np.stack([m.predict(a) for m in K],1) for K in ms],0); j=nn.kneighbors(rg(p),return_distance=False); v=T[j[np.arange(len(j)),r.integers(0,40,len(j))]].copy()
            lit=v.mean(1)>40; v[lit]=np.clip(v[lit]+r.integers(-5,6,(lit.sum(),3)),0,255); X[y[w],x[w]]=v       # fix 2
    return X
key=lambda c:(c.astype(int)@[65536,256,1])
def video(c):                                            # could a video give this colour? (usual conversion, as in precision.py's first set, checked by turning back and forth)
    q=np.rint(fwd(c)); inv=np.linalg.inv(M); o=np.zeros(len(c),bool)
    for dy in (-1,0,1):
        for du in (-1,0,1):
            for dv in (-1,0,1): o|=(np.clip(np.rint((q+[dy,du,dv]-[16,128,128])@inv.T),0,255)==c).all(1)
    return o.mean()
def small(X):
    f=X.reshape(-1,3).astype(int); s,u=f[kf],f[~kf]; dk=lambda c:c[c.mean(1)<=40]; g=lambda c:(c.max(1)==c.min(1)).mean(); lu=u[u.mean(1)>40]
    return dict(brightness_exact=float((np.abs(fwd(s)-L)[:,0]<=.508).mean()),video_colours_shown=float(video(s[s.mean(1)>40])),video_colours_unseen=float(video(lu)),grey_dark_shown=float(g(dk(s))),grey_dark_unseen=float(g(dk(u))),unseen_colour_also_shown=float(np.isin(key(lu),key(s)).mean()))
if __name__=="__main__":
    J=[]
    for hue in (12,25,60):
        for seed in (1,2):
            t=time.time(); X=joint(hue,seed); r=table(X,phase,U)[0]; kc=lock2.k2(X,phase,U,"colour"); own=abs(r["e median difference"][1]-r["e median difference"][0])/5+abs(kc[4]); J.append((own,hue,seed,X)); print(f"try hue {hue} seed {seed}: median difference {r['e median difference'][0]:.1f}/{r['e median difference'][1]:.1f}, colour link {kc[4]:+.1f} sd, own score {own:.2f}  ({time.time()-t:.0f} s)",flush=True)
    b=min(J,key=lambda q:q[0]); X=b[3]; print("kept: hue",b[1],"seed",b[2]); Image.fromarray(X.astype(np.uint8)).save(S+"/better.png"); np.save(S+"/better.npy",X.astype(np.uint8))
    A=table(P.astype(float),phase,U)[0]; B=table(X,phase,U)[0]
    for c in A: print(f"  {c:32s} account {A[c][0]:8.3f} {A[c][1]:8.3f} p {A[c][2]:.2g} | fake {B[c][0]:8.3f} {B[c][1]:8.3f} p {B[c][2]:.2g}{'  F' if not B[c][2]>=.001 else ''}")
    for w in ("brightness","colour"): q=lock2.k2(X,phase,U,w); print(f"  k2 {w}: fake {q[4]:+.1f} sd{'  F' if q[5] else ''}")
    for n,Z in (("account",P),("fake",X)): print("  ",n,{k:round(v,4) for k,v in small(Z).items()})
    for n,Z in (("account",P),("fake",X)): a,c=learned(Z,phase,U); print(f"  learned test, {n}: {a:.4f}  controls {min(c):.4f} to {max(c):.4f}{'  F' if a>max(c) and a>.52 else ''}",flush=True)
    def held(Z):
        Z=Z.astype(np.float32); g=Z.mean(2); h1=Z[...,0]-Z[...,1]; h2=Z[...,1]-Z[...,2]; F=np.stack([np.roll(v,(-a,-b),(0,1)) for v in (g,h1,h2) for a in range(-3,4) for b in range(-3,4)],-1); ok=blur5(g,np.ones(g.shape,bool))>15; B=np.mgrid[:250,:250][0]//25%5
        def auc(lab,use):
            p=np.zeros(g.shape)
            for k in range(5): tr,te=use&(B!=k),use&(B==k); p[te]=RandomForestClassifier(200,min_samples_leaf=10,class_weight="balanced",n_jobs=2,random_state=0).fit(F[tr],lab[tr]).predict_proba(F[te])[:,1]
            return roc_auc_score(lab[use],p[use])
        un=np.isin(phase,U); a=auc(un,ok); c=[]
        for s in range(1,19):
            V=(np.array(U)+s)%19
            if not set(V)&set(U) and len(c)<8: c.append(auc(np.isin(phase,V),ok&~un))
        return a,c
    for n,Z in (("account",P),("fake",X)): a,c=held(Z); print(f"  HELD BACK, {n}: {a:.4f}  controls {min(c):.4f} to {max(c):.4f}{'  F' if a>max(c) else ''}",flush=True)
