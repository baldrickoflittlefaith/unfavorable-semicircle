"""Test 4: are the shapes built in layers like DUAL? Marks in CHECKS.txt.   $P $R/t4_layers.py old|new > $R/t4_*.txt"""
import sys,io,contextlib,pickle; sys.path[:0]=["analysis/rerun-shapes","analysis/shape-views","analysis/slim-model"]; from shapes import *; from scipy.spatial import cKDTree
NAMES="stem cullet locus breadth diagonal point slim".split(); mode=sys.argv[1]
if mode=="old":      # layered.py, its text unchanged, with our inputs put into its table of shapes
    here=sys.modules.pop("shapes"); src=open("analysis/shape-views/layered.py").read(); import importlib.util as U; sp=U.spec_from_file_location("shapes","analysis/shape-views/shapes.py"); m=U.module_from_spec(sp); sp.loader.exec_module(m); sys.modules["shapes"]=m
    for n in NAMES+["dual-points"]: m.S[n]=(lambda n=n:here.shape(n))
    keep=m.distinct; m.distinct=lambda P:keep(P) if P.min()>=0 and P.max()>40 else np.unique(P.round(3),axis=0)
    sys.argv=["layered.py","fend","breadth","dual-points"]+[n for n in NAMES if n!="breadth"]; exec(src); sys.exit()
i=np.arange(2000)+.5; ph=np.arccos(1-i/2000); th=np.pi*(1+5**.5)*i; AX=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1); c15=np.cos(np.radians(15))
def norm(P): lo,hi=P.min(0),P.max(0); return (P-(lo+hi)/2)*256/(hi-lo).max()
def patches(P,R=9.,n=20000,seed=1):
    rng=np.random.default_rng(seed); P=norm(P); P=P if len(P)<300000 else P[rng.choice(len(P),300000,replace=False)]; T=cKDTree(P); r=rng.choice(len(P),min(n,len(P)),replace=False); N=[];Q=[];s=[]
    for a in range(0,len(r),500):
        for q in T.query_ball_point(P[r[a:a+500]],R):
            if len(q)<25: continue
            q=P[q]; c=q.mean(0); w,e=np.linalg.eigh((q-c).T@(q-c)/len(q)); s.append(w[0]**.5)
            if w[0]<.25*w[1]: N.append(e[:,0]); Q.append(c)
    return np.array(Q).reshape(-1,3),np.array(N).reshape(-1,3),np.ones(len(N)),len(N)/len(r),np.quantile(s,.1) if s else np.nan
def faces(V,F): V=norm(V); q=V[F]; a=np.cross(q[:,2]-q[:,0],q[:,3]-q[:,1])/2 if F.shape[1]==4 else np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0])/2; l=np.linalg.norm(a,axis=1); k=l>1e-9; return q.mean(1)[k],a[k]/l[k][:,None],l[k]
def judge(C,N,w):
    if len(N)<400: return None
    A=np.concatenate([AX,np.eye(3)]); f=np.concatenate([((np.abs(N@A[k:k+100].T)>c15)*w[:,None]).sum(0) for k in range(0,len(A),100)])/w.sum(); b=int(f.argmax()); a=A[b]
    side=[k for k in range(len(A)) if abs(A[k]@a)<.05]; u=side[int(np.argmax(f[side]))]; v=np.cross(a,A[u]); s2=((np.abs(N@v)>c15)*w).sum()/w.sum(); sq=max(f[u],s2); on_=np.abs(N@a)>c15; z=C[on_]@a; al=C@a; h=np.histogram(z,40,(al.min(),al.max()),weights=w[on_])[0]; h=h/h.sum(); t=np.convolve(np.pad(h,1),[1,1,1],"valid")
    lev=[k for k in range(40) if t[k]>=.08 and h[k]==h[max(0,k-2):k+3].max() and h[k]>0]; return dict(facing=f[b],square=(f[u],s2),axis=a.round(2).tolist(),levels=len(lev),where=[k*2.5+1.2 for k in lev],colour=f[-3:].round(3).tolist(),ok=bool(f[b]>=.10 and f[b]>=2*sq and len(lev)>=3))
def say(n,Q,extra=""):
    C,N,w=Q[:3]; j=judge(C,N,w)
    if j is None: print(f"{n:58s} too few clear patches ({len(N)}) {extra}",flush=True); return None
    print(f"{n:58s} facing {j['facing']:.3f} along {j['axis']}, square to it {j['square'][0]:.3f} {j['square'][1]:.3f}; red green blue {j['colour']}; levels {j['levels']} at % {[round(x) for x in j['where']]} -> {'LAYERED' if j['ok'] else 'no'} {extra}",flush=True); return j["ok"]
if __name__=="__main__":
    rng=np.random.default_rng(4); DV,DF=mesh("dual"); size=lambda P:np.ptp(P,0).max()
    print("BY PATCHES OF POINTS (radius 9 after the longest side is made 256)"); st={}
    for n in ["dual-points"]+NAMES+["fend"]:
        P=shape(n); q=patches(P); st[n]=(len(P),size(P),q[4]); say(n,q,f"| clear {q[3]:.2f}, thinnest spread {q[4]:.2f}")
        for k,t in ((slice(0,len(P)//2),"first half of the list"),(slice(len(P)//2,None),"second half")):
            if n not in("cullet","point","slim"): say("   "+t,patches(P[k]))
    print("BY FACES")
    for n in ("dual","cullet","point","slim"): say(n,faces(*mesh(n)))
    print("CONTROL, OURS: DUAL's solid with the number of points of each shape, and noise added until its thinnest spread is as large")
    for n in NAMES:
        N,s,t=st[n]; base=on(DV,DF,min(N,300000),rng); base=norm(base); best=None
        for e in (0,.5,1,1.5,2,2.5,3,4,5,6): q=patches(base+rng.normal(0,1,base.shape)*e); best=q if best is None or abs(q[4]-t)<abs(best[0][4]-t) else best; best=best if isinstance(best[0],tuple) else (best,e); best=(q,e) if abs(q[4]-t)<=abs(best[0][4]-t) else best
        say(f"DUAL as {n}",best[0],f"| noise {best[1]} , clear {best[0][3]:.2f}, thinnest spread {best[0][4]:.2f} for {t:.2f}")
    from lib import cross,largest,ND
    def coarse(V,F,scale,rng,turn):
        T=(V@turn.T)[tri(np.asarray(F))]; lo,hi=T.min((0,1)),T.max((0,1)); G=np.pad(largest(cross((T-(lo+hi)/2)/(hi-lo).max()*32*scale+16+rng.uniform(-.5,.5,3),33)[0]).astype(float),2)     # Remesh at 32 boxes: parity, largest piece
        X=G>0; P=[];Q=[]; idx={}
        for a in range(3):
            u,v=(a+1)%3,(a+2)%3; d=np.diff(X.astype(int),axis=a)
            for i in np.argwhere(d!=0):
                q=[]
                for b in ((0,0),(-1,0),(-1,-1),(0,-1)): k=i.copy(); k[u]+=b[0]; k[v]+=b[1]; q.append(idx.setdefault(tuple(k),len(idx)))
                Q.append(q if d[tuple(i)]>0 else q[::-1])
        V2=np.array(list(idx),float); Q=np.array(Q); E=np.unique(np.sort(np.r_[Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]],1),axis=0); n=np.bincount(E.ravel(),minlength=len(V2))
        for _ in range(6): s=np.zeros_like(V2); np.add.at(s,E[:,0],V2[E[:,1]]); np.add.at(s,E[:,1],V2[E[:,0]]); V2=(V2+s/n[:,None])/2
        return V2,Q
    from scipy.spatial.transform import Rotation
    for k in range(6): t=np.eye(3) if k<2 else Rotation.random(random_state=k).as_matrix(); V2,Q=coarse(DV,DF,.9,rng,t); say(f"DUAL as slim, by faces, try {k+1}{' (turned freely)' if k>1 else ''}",faces(V2,Q),f"| {len(Q)} squares")
    print("LUCK: models of analysis/slim-model kept with their triangles"); K=pickle.load(open(O+"/slim-model/col.pkl.keep","rb")); c={"patches":[0,0],"faces":[0,0],"coarse":[0,0]}
    for n,V,F in K[:100]:
        with contextlib.redirect_stdout(io.StringIO()):
            try:
                F=F[(F>=0).all(1)&(F<len(V)).all(1)]
                for m,q in (("patches",lambda:patches(on(V,F,100000,rng),n=6000)),("faces",lambda:faces(V,F)),("coarse",lambda:faces(*coarse(V,F,.9,rng,np.eye(3))))): r=say(n,q()); c[m][0]+=r is True; c[m][1]+=r is not None
            except Exception as x: print(x,file=sys.stderr)
    print("   pass:",{k:f"{a} of {b}" for k,(a,b) in c.items()})
