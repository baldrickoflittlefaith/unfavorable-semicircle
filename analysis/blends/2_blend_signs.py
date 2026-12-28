#!/usr/bin/env python3
"""Look for signs that a set of colours is a flat colour C blended with a noise picture N.
python3 -I 2_blend_signs.py OUT.tsv NAME=FILE[:KEY[:FILTER]] ...
FILE: .rgb (3 bytes a pixel), .npz (KEY = array, or * for every array in it; season=K picks a season from tab.npz), folder of .rgb.
Signs: (a) per-channel ceiling with a pile-up; (b) two common non-grey colours that add to white (C with black N, C with white N: difference, exclusion, XOR);
(c) for grey N: colours lie on the path C blended with n=0..255. Compared with the best straight line through the cloud, because a line fits any single-hue picture."""
import sys,os,glob,numpy as np
F={"difference":lambda C,n:np.abs(C-n),"exclusion":lambda C,n:C+n-2*C*n/255,"multiply":lambda C,n:C*n/255,"screen":lambda C,n:C+n-C*n/255,
   "xor":lambda C,n:np.bitwise_xor(C.astype(int),n.astype(int)).astype(float)}
nn=np.arange(0,256,5.)
def path_dist(X,C,f):
    P=F[f](C[:,None,:],nn[None,:,None])                                   # C x n x 3
    d=((X[None,:,None,:]-P[:,None,:,:]).astype(np.float32)**2).sum(-1).min(-1); return np.sqrt(d)   # C x points
def fit(X,f,rng):
    A=X[rng.choice(len(X),min(120,len(X)),False)]; g=np.arange(0,256,32.)+15; C=np.array(np.meshgrid(g,g,g,indexing="ij")).reshape(3,-1).T
    s=np.concatenate([np.median(path_dist(A,c,f),1) for c in np.array_split(C,8)]); C=C[np.argsort(s)[:6]]
    st=16.
    while st>=1:
        o=np.array(np.meshgrid(*[[-st,0,st]]*3)).reshape(3,-1).T; K=np.unique(np.clip((C[:,None]+o[None]).reshape(-1,3),0,255),axis=0)
        s=np.concatenate([np.median(path_dist(A,c,f),1) for c in np.array_split(K,4)]); C=K[np.argsort(s)[:4]]; st/=2
    d=path_dist(X,C[:1],f)[0]; return np.median(d),C[0]
def line(X,rng):
    best=9e9
    for _ in range(300):
        a,b=X[rng.choice(len(X),2,False)]; u=b-a; l=np.linalg.norm(u)
        if l<20: continue
        w=X-a; d=np.linalg.norm(w-np.outer(w@u/l,u/l),axis=1); best=min(best,np.median(d))
    return best
def common(X,k=12):
    q=np.round(X/3).astype(int); u,i,c=np.unique(q,axis=0,return_inverse=True,return_counts=True); o=np.argsort(-c)[:k]; return u[o]*3,c[o]/len(X)
def study(name,X,out,rng):
    X=X[np.isfinite(X).all(1)&(X.min(1)>=0)].astype(float)
    if len(X)<60: return
    hi=np.percentile(X,99.8,axis=0);lo=np.percentile(X,.2,axis=0);pile=[(np.abs(X[:,c]-hi[c])<=3).mean()/max(1e-4,((X[:,c]<hi[c]-3)&(X[:,c]>=hi[c]-10)).mean()) for c in range(3)]
    U,p=common(X);pairs=[(U[i].tolist(),U[j].tolist(),round(float(p[i]),3),round(float(p[j]),3)) for i in range(len(U)) for j in range(i) if np.abs(U[i]+U[j]-255).max()<=8 and np.ptp(U[i])>30 and min(p[i],p[j])>.004]
    S=X[rng.choice(len(X),min(1500,len(X)),False)]; sd=S.std(0).mean()
    if sd<2: r="flat";b=""
    else:
        l=line(S,rng); v={f:fit(S,f,rng) for f in F}; r=f"{l:.1f}\t"+"\t".join(f"{v[f][0]:.1f} {v[f][1].astype(int).tolist()}" for f in F)
    out.write(f"{name}\t{len(X)}\t{lo.astype(int)}\t{hi.astype(int)}\t{np.round(pile,1)}\t{sd:.0f}\t{pairs[:3]}\t{r}\n");out.flush()
if __name__=="__main__":
    rng=np.random.default_rng(0);out=open(sys.argv[1],"w");out.write("name\tn\tlow\thigh\tpile_at_high/just_below\tsd\tpairs_adding_to_white\tline\t"+"\t".join(F)+"\n")
    for a in sys.argv[2:]:
        nm,p=a.split("=",1);q=p.split(":")
        if os.path.isdir(q[0]):
            for f in sorted(glob.glob(q[0]+"/*.rgb")): study(nm+os.path.basename(f)[:-4],np.fromfile(f,np.uint8).reshape(-1,3),out,rng)
        elif q[0].endswith(".rgb"): study(nm,np.fromfile(q[0],np.uint8).reshape(-1,3),out,rng)
        else:
            z=np.load(q[0])
            if len(q)>2: 
                for s in np.unique(z["season"]): study(nm+str(s),z[q[1]][z["season"]==s],out,rng)
            else:
                for k in (z.files if q[1]=="*" else [q[1]]): study(nm+(k if q[1]=="*" else ""),z[k][...,:3].reshape(-1,3),out,rng)
