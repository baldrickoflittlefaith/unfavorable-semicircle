"""2: is a video, or a series of clips, a piece of another?  Five colours in a row as a key.  Use: python3 -B rows.py > rows.txt"""
import glob,os,re,sys,resource,numpy as np; from scipy.spatial import cKDTree; resource.setrlimit(resource.RLIMIT_AS,(3*10**9,3*10**9))
R="viewer/composites/"; g=np.random.default_rng(1); F=[f for f in sorted(glob.glob(R+"**/*.rgb",recursive=True)) if not re.search(r"(moth|locus|fend|dual|breadth|broad|slim|clean)-(?!0\.)|/composites/b\w+\.rgb",f)]
fam=lambda f:re.sub(r"[-/]?\d+[ab]?$","",f[len(R):-4]) if "season" not in f else f[len(R):-4]
def closed(f):
    a=np.fromfile(f,np.uint8).reshape(-1,3).astype(np.int16); k=np.ones(len(a),bool); last=a[0]
    d=np.abs(np.diff(a,axis=0)).max(1); k[1:]=d>3; i=np.flatnonzero(k); return a[i],i
def keys(a):
    if len(a)<5: return np.zeros((0,15),np.float32),np.zeros(0,int)
    d=np.abs(np.diff(a,axis=0)).max(1)>=12; ok=d[:-3]&d[1:-2]&d[2:-1]&d[3:]; i=np.flatnonzero(ok); return np.concatenate([a[i+j] for j in range(5)],1).astype(np.float32),i
K=[];W=[];P=[];C=[closed(f) for f in F]
for n,(a,i) in enumerate(C): k,p=keys(a); K.append(k); P.append(p); W.append(np.full(len(k),n,np.int16))
own=[len(k) for k in K]; K=np.concatenate(K); W=np.concatenate(W); P=np.concatenate(P).astype(np.int32); print(len(F),"files",len(K),"keys",flush=True)
K=K.astype(float); T=cKDTree(K,copy_data=False,balanced_tree=False,compact_nodes=False); print("tree",flush=True)
del K
def ask(k,q0,me,fm):
    d,r=T.query(k,k=40,distance_upper_bound=11); r=[x[np.isfinite(y)] for x,y in zip(r,d)]; o={}
    for q,l in zip(q0,r):
        for x in l:
            t=int(W[x])
            if t==me or fm[t]==fm[me]: continue
            o.setdefault(t,[]).append((int(q),int(P[x])))
    return o
fm=[fam(f) for f in F]; tot=0
def best(h):                                             # most keys in order within 400 places of the target, with the query moving the same way
    h=np.array(sorted(h)); o=(0,0,0)
    for j in range(min(len(h),400)):
        q,t=h[j*len(h)//min(len(h),400)]; m=(np.abs(h[:,1]-t)<400)&(np.abs(h[:,0]-q)<400)&(np.abs((h[:,1]-t)-(h[:,0]-q))<.35*np.abs(h[:,0]-q)+3); n=len(set(h[m][:,0].tolist()))
        if n>o[0]: o=(n,int(q),int(t))
    return o
for n,f in enumerate(F):
    a,i=C[n]; 
    for kind in ("","backwards","negative","random order"):
        b={"":a,"backwards":a[::-1],"negative":255-a,"random order":a[g.permutation(len(a))]}[kind]; k,p=keys(b)
        if len(k)>3000: s=np.sort(g.choice(len(k)-60 if len(k)>60 else len(k),50,replace=False)); s=np.unique((s[:,None]+np.arange(60)).ravel()); s=s[s<len(k)]; k,p=k[s],p[s]
        if not len(k): continue
        h=ask(k,p,n,fm)
        for t,v in h.items():
            x=best(v)
            if x[0]>=(5 if kind!="random order" else 2): print(f"{f[len(R):-4]:28s} {kind:12s} in {F[t][len(R):-4]:28s} {x[0]:4d} keys together of {len(k)} asked; from frame {int(i[x[1]]) if kind!='backwards' else -1} at frame {int(C[t][1][x[2]])}",flush=True)
print("keys of each file:",{f[len(R):-4]:o for f,o in zip(F,own) if o<30})
