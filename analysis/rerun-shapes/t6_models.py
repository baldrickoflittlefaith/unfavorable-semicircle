"""Test 6: are the shapes freely available 3D models? Marks in CHECKS.txt.   $P $R/t6_models.py repeat|control NAME...|search NAME...|gapcontrol NAME...|gap NAME...   > $R/t6_*.txt
Search programs: analysis/slim-model/lib.py and analysis/unreal/shape.py, not changed. Collections: OLDWORK/slim-model/col.pkl, OLDWORK/unreal-work/all.pkl"""
import sys,os,pickle,time; sys.path[:0]=["analysis/rerun-shapes","analysis/slim-model"]; from shapes import *; from lib import *; mode,want=sys.argv[1],sys.argv[2:]; COL=O+"/slim-model/col.pkl"; NP=2700
def noise(n): return dict(stem=.5,locus=.5,breadth=1.6,diagonal=1.6).get(n,0)       # levels: spread of a point across the surface, set beforehand from the older studies (LOCUS 0.39 box of 1.24; video 1.6)
def solid_of(n):
    "the shape as whole grid points inside it, about 2,700"
    m=mesh(n)
    if m is not None:
        V,F=m; V=V[np.unique(F)] if 0 else V; T0=V[tri(np.asarray(F))]; lo,hi=T0.min((0,1)),T0.max((0,1)); f=lambda k:full(T0,lo,hi,k)
    else: P=shape(n); f=lambda k:cloud(P,k)
    a,b=10.,75.
    for _ in range(12):
        k=(a+b)/2; X=f(k)
        if len(X)<NP: a=k
        else: b=k
    return X,k
def full(T0,lo,hi,k):      # as "full" in lib.solids: everything enclosed, by crossings or by touched boxes
    N=int(k)+7; T=(T0-(lo+hi)/2)/(hi-lo).max()*k+(N-1)/2; P,Q=cross(T,N); M=np.zeros((N,)*3,np.uint8); touch(T,N,M); H=ND.binary_erosion(ND.binary_fill_holes(M))|P|Q; return np.argwhere(ND.binary_fill_holes(H))
def cloud(P,k):            # as lib.solid_points: boxes touched, closed by one step, filled
    P=P if len(P)<400000 else P[np.random.default_rng(0).choice(len(P),400000,replace=False)]; lo,hi=np.quantile(P,.0005,0),np.quantile(P,.9995,0); P=P[((P>=lo)&(P<=hi)).all(1)]; N=int(k)+9; g=np.rint((P-(lo+hi)/2)/(hi-lo).max()*k+(N-1)/2).astype(int); c=np.zeros((N,)*3); np.add.at(c,tuple(g.T),1); M=c>=(2 if len(P)>100000 else 1); M=ND.binary_closing(M,ND.generate_binary_structure(3,1)); return np.argwhere(ND.binary_fill_holes(M))
def like(n,V,F,rng):
    "OURS: a model brought to the state of a shape: same kind of input, same noise, turned freely -> inside points"
    A=Rotation.random(random_state=int(rng.integers(1<<30))).as_matrix()@np.diag([rng.choice([-1,1]),1,1]); W=V@A.T; F=F[(F>=0).all(1)&(F<len(V)).all(1)]; u=np.unique(F); s=np.ptp(W[u],0).max(); P0=shape(n) if mesh(n) is None else None
    if P0 is None: T0=W[F]; lo,hi=T0.min((0,1)),T0.max((0,1)); f=lambda k:full(T0,lo,hi,k)
    else: c=min(len(P0),400000); P=on(W,F,c,rng)/s*np.ptp(P0,0).max(); P=P+rng.normal(0,noise(n),P.shape); f=lambda k:cloud(P,k)
    a,b=10.,75.
    for _ in range(12):
        k=(a+b)/2; X=f(k)
        if len(X)<NP: a=k
        else: b=k
    return X,k
if mode in("repeat","control","search"): S=pickle.load(open(COL,"rb")); by={}; [by.setdefault(m["name"],[]).append(m) for m in S]
top2=lambda T,ms:(lambda r:(max(x[0][0] for x in r),max(x[1][0] for x in r)))([T.match(m) for m in ms])
if mode=="repeat":
    T=Target(slim()); r=[l.split("\t") for l in open("analysis/slim-model/scores.tsv").read().splitlines()[1:]]
    for q in r[:3]+r[1000:1003]: a,b=top2(T,by[q[3]]); print(f"SLIM again: right angles {a:.4f} (old {q[0]}), free {b:.4f} (old {q[1]})",flush=True)
if mode=="control":
    K=pickle.load(open(COL+".keep","rb")); names=[n for n in by if not n.startswith("project")]
    for n in want:
        rng=np.random.default_rng(6); I,k=solid_of(n); T=Target(I); own=[x for x in by if x.startswith("project/"+n.upper())]; s=[(round(top2(T,by[x])[1],3),x) for x in own]; print(f"{n}: {len(I)} points inside, {k:.1f} boxes along the longest side | against this project's own copies {sorted(s,reverse=True)[:3]}",flush=True); g=0; sc=[]; t=0
        for i in rng.permutation(len(K)):
            m,V,F=K[i]
            try: X,k2=like(n,V.astype(float),F,rng)
            except Exception as e: continue
            if not 1500<len(X)<4500 or m.startswith("project"): continue
            T=Target(X); r=top2(T,by[m])[1]; w=max(top2(T,by[names[j]])[1] for j in rng.permutation(len(names))[:120] if names[j]!=m); t+=1; g+=r>.7 and r>w; sc.append((round(r,2),round(w,2)))
            if t==12: break
        print(f"   OURS: {t} models brought to its state: first and over 0.70 in {g}; first in {sum(a>b for a,b in sc)}; lead over 0.10 in {sum(a-b>.1 for a,b in sc)}; (right, best wrong of 120): {sc}",flush=True)
if mode=="search":
    for n in want:
        t=time.time(); I,k=solid_of(n); T=Target(I); R={}
        for m in S:
            a,b=T.match(m); x=R.get(m["name"],(0,0)); R[m["name"]]=(max(x[0],a[0]),max(x[1],b[0]))
        q=sorted(((max(v),v[0],v[1],x) for x,v in R.items()),reverse=True); open(f"analysis/rerun-shapes/t6_overlap_{n}.tsv","w").writelines(["best\tright_angles\tfree\tmodel\n"]+["%.4f\t%.4f\t%.4f\t%s\n"%z for z in q]); f=[z for z in q if not z[3].startswith("project/")]; v=np.array([z[0] for z in f])
        print(f"{n}: {len(I)} points, {len(f)} models, {time.time()-t:.0f} s | best {v[0]:.3f}, second {v[1]:.3f}, third {v[2]:.3f}; 99% {np.quantile(v,.99):.3f}, middle {np.median(v):.3f} | {'MATCH' if v[0]>=.7 and v[0]-v[1]>.1 else 'POSSIBLE' if v[0]>=.6 and v[0]-v[1]>.05 else 'NO MATCH'} | this project's own copies: {[(round(z[0],3),z[3][8:]) for z in q if z[3].startswith('project/')][:3]}",flush=True)
if mode in("gapcontrol","gap"):
    import importlib.util as U; sp=U.spec_from_file_location("us","analysis/unreal/shape.py"); us=U.module_from_spec(sp); sp.loader.exec_module(us); M=pickle.load(open(O+"/unreal-work/all.pkl","rb")); TOP=3
    def clean(P,k): c=np.floor(P/4).astype(int)@[1,1000,1000000]; u,i,n=np.unique(c,return_inverse=True,return_counts=True); return P[n[i.ravel()]>=k]
    def pts(n): P=shape(n); return clean(P,6) if len(P)>100000 else P
    if mode=="gapcontrol":
        T=us.Target(us.even(np.load(O+"/unreal-work/dual.npy"))); old={l.split("\t")[4].strip():l.split("\t")[2] for l in open("analysis/unreal/results/shape-scores.tsv") if l.startswith("dual\tplain")}; 
        for m in M[:3]+M[900:902]: print(f"DUAL again, plain, 8 places refined {T.match(m[1])[0][0]:.4f} (old {old.get(m[0])}); with 3 places {T.match(m[1],top=3)[0][0]:.4f}",flush=True)
        big=[m for m in M if len(m[1])>=5000]
        for n in want:
            P=pts(n); T=us.Target(us.even(P)); v=[[y[0] for y in T.match(us.even(us.degrade(P,s,e,1)),top=TOP)] for e in(1.5,3) for s in range(3)]; print(f"{n}: OURS, noisy copies of itself (1.5 and 3 levels, three each): plain {[round(x[0],3) for x in v]}, stretched {[round(x[1],3) for x in v]}",flush=True); r=np.random.default_rng(7); ok=[0,0]; sc=[]
            for k in r.permutation(len(big)):
                if len(sc)==12: break
                Q=us.degrade(big[k][1],int(k),max(noise(n),.5),1); Q=Q[r.choice(len(Q),min(len(Q),len(P)),replace=False)]
                if us.norm(us.even(Q),True) is None: continue       # a flat model cannot be made round, so it cannot be a target
                T=us.Target(us.even(Q)); C=[big[k]]+[big[j] for j in r.permutation(len(big))[:40] if j!=k]; x=np.array([[y[0] for y in T.match(c[1],top=TOP)] for c in C]); ok=[ok[s]+(x[0,s]<=x[:,s].min()) for s in(0,1)]; sc.append((round(x[0,0],3),round(x[1:,0].min(),3)))
            print(f"   OURS: 12 models brought to its state, first of 41: plain {ok[0]}, stretched {ok[1]}; plain (right, best wrong) {sc}",flush=True)
    else:
        for n in want:
            t=time.time(); T=us.Target(us.even(pts(n))); R=[(m[0],)+tuple(y[0] for y in T.match(m[1],top=TOP)) for m in M]; open(f"analysis/rerun-shapes/t6_gap_{n}.tsv","w").writelines(["plain\tstretched\tmodel\n"]+["%.4f\t%.4f\t%s\n"%(a,b,m) for m,a,b in sorted(R,key=lambda x:min(x[1:]))])
            for s,l in((1,"plain"),(2,"stretched")): v=np.sort([x[s] for x in R]); print(f"{n}, {l}: {len(v)} models, best {v[0]:.3f}, second {v[1]:.3f}, third {v[2]:.3f}, 1% {np.quantile(v,.01):.3f}, middle {np.median(v):.3f} | {'UNDER 0.07' if v[0]<.07 else 'no'}{' and 0.02 ahead' if v[1]-v[0]>=.02 else ''} | {time.time()-t:.0f} s",flush=True)
