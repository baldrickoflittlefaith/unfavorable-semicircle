"""Test 3: one picture minus another, one colour for each true pixel, woven parts apart. Marks in CHECKS.txt.   $P $R/t3_pairs.py lists|laid|control > $R/t3_*.txt"""
import sys,itertools,csv,numpy as np
Z=np.load("analysis/shared-sources/set.npz"); T={r["name"]:r for r in csv.DictReader(open("analysis/shared-sources/set.tsv"),delimiter="\t")}; SAME=[{"LOCK","RELOCK"},{"BRILL","BRILL 49999","BRINE","NIL"},{"HARVEST","DEPTH"},{"FMI","Season 7b"}]
group=lambda n:T[n]["video"]
def related(a,b): return group(a)==group(b) or any({group(a),group(b)}<=s for s in SAME)
def pk(a,L=1500):      # from pairs.py, unchanged but for empty places: a step to or from one counts as no change
    d=np.sign(np.diff(np.where(a<0,0,a).astype(int).sum(1))).astype(float); d[(a[1:,0]<0)|(a[:-1,0]<0)]=0; d-=d.mean(); n=len(d)
    if d.std()==0: return np.zeros(10)
    m=1<<(2*n-1).bit_length(); ac=np.fft.irfft(np.abs(np.fft.rfft(d,m))**2,m)[:min(L,n//3)]; return ac/ac[0]*n**.5
hits=lambda z,t=5.5:{i:z[i] for i in range(9,len(z)) if z[i]>t}
def combos(A,B):
    e=(A[:,0]<0)|(B[:,0]<0); f=lambda x:np.where(e[:,None],-1,x); a,b=A.astype(int),B.astype(int); sa,sb=(np.argsort(np.where(e,999,x.sum(1)),kind="stable") for x in(a,b)); r=b[::-1]
    return (("xor",f(a^b)),("diff",f(a-b+255)),("prod",f(a*b)),("xor rev",np.where(((a[:,0]<0)|(r[:,0]<0))[:,None],-1,a^r)),("perm b by a",b[sa]),("perm a by b",a[sb]))
def news(x,ba,bb):
    n=len(x); z=pk(x); h=[pk(x[:n//2]),pk(x[n//2:])]; o={}
    for i,v in hits(z).items():
        if any(abs(i-j)<=3 for j in list(ba)+list(bb)) or any(min(i%j,j-i%j)<=3 for q in(ba,bb) for j in sorted(q,key=lambda t:-q[t])[:3]): continue
        both=all(len(k)>i and k[i]>5.5 for k in h); o[i]=(round(float(v),1),both)
    return o
def lists(L,pairs,own):
    tries=0; F=[]
    for a,b in pairs:
        n=min(len(L[a]),len(L[b]),300000)
        if n<600: continue
        for nm,x in combos(L[a][:n],L[b][:n]):
            tries+=1; o=news(x,own[a],own[b]); g={i:v for i,v in o.items() if v[1] or v[0]>8}
            if o: F.append((max(v[0] for v in o.values()),a,b,nm,sorted(o.items(),key=lambda t:-t[1][0])[:4],bool(g)))
    return tries,sorted(F,key=lambda t:-t[0])
def rough(D,ok):
    s=c=0
    for ax in(0,1): u=np.abs(np.diff(D,axis=ax)).sum(-1); o=ok[1:]&ok[:-1] if ax==0 else ok[:,1:]&ok[:,:-1]; s+=u[o].sum(); c+=o.sum()
    return s/max(c,1)/3
def laid(A,B,rng,shifts=300):
    "-> for each way: roughness at the right place, middle and least over the shifts and turns"
    A,B=A.astype(int),B.astype(int); H,V=A.shape[:2]; out={}
    ways=(("A - B",lambda a,b:a-b),("A - negative of B",lambda a,b:a+b),("A xor B",lambda a,b:a^b)); places=[(B,0,0)]
    turns=[np.rot90(q,k) for q in(B,B[:,::-1]) for k in range(4)][1:]; places+=[(t,0,0) for t in turns if t.shape==B.shape]; places+=[(B,int(rng.integers(0,H)),int(rng.integers(0,V))) for _ in range(shifts)]
    v=np.zeros((3,len(places)))
    for j,(b,y,x) in enumerate(places):
        b=np.roll(b,(y,x),(0,1)); ok=(A[...,0]>=0)&(b[...,0]>=0)
        for i,(n,f) in enumerate(ways): v[i,j]=rough(f(A,np.maximum(b,0)),ok)
    for i,(n,f) in enumerate(ways): r=v[i,1:]; r=r[~((np.array([p[1:] for p in places[1:]])==0).all(1)&False)]; out[n]=(v[i,0],np.median(r),r.min(),bool(v[i,0]<r.min() and v[i,0]<.95*np.median(r)))
    return out
if __name__=="__main__":
    m=sys.argv[1]; rng=np.random.default_rng(1); names=[n for n in Z.files if n not in("GOLDEN","HARVEST")]; L={n:Z[n].reshape(-1,3) for n in names}; W=[n for n in names if len(L[n])>1000]
    if m in("lists","control"): own={n:hits(pk(L[n][:300000])) for n in W}
    if m=="lists":
        P=[(a,b) for a,b in itertools.combinations(W,2) if not related(a,b)]; P+=[("FOND bands","FOND lines"),("JALVINSACH even rows","JALVINSACH odd rows")]; t,F=lists(L,P,own); print(len(W),"pictures,",len(P),"pairs,",t,"combinations; with a new width over 5.5:",len(F),"; that pass (both halves, or over 8):",sum(f[5] for f in F))
        for f in F[:25]: print("  ","PASS" if f[5] else "    ",f[:5])
        print("passes further down:",[f[:5] for f in F[25:] if f[5]])
        # luck: the second list read from a random place on
        L2=dict(L); c=0; tot=0
        for a,b in [P[k] for k in rng.permutation(len(P))[:200]]: L2[b]=np.roll(L[b],int(rng.integers(500,len(L[b])-100)),0); t,F=lists(L2,[(a,b)],own); tot+=t; c+=sum(f[5] for f in F); L2[b]=L[b]
        print(f"LUCK: 200 of the pairs with the second list started elsewhere: {c} passes in {tot} combinations")
    if m=="laid":
        by={}; [by.setdefault(Z[n].shape,[]).append(n) for n in Z.files]; P=[(a,b) for v in by.values() for a,b in itertools.combinations(v,2)]
        P+=[("FOND bands","FOND lines"),("BRINE","BRILL"),("BRILL 49999","BRILL"),("CLEAN","BROTHER"),("GOLDEN","DUAL as posted"),("BROAD","BRILL"),("RAPID","JALVINSACH"),("HARVEST bottom","DEPTH"),("SN BELT","CFO"),("STRAND","RAPID"),("SECOND","JALVINSACH even rows")]; seen=set()
        for a,b in P:
            if (b,a) in seen or (a,b) in seen: continue
            seen.add((a,b)); g=lambda n:np.fromfile("viewer/composites/one-offs/jalvinsach.rgb",np.uint8).reshape(500,500,3).astype(np.int16) if n=="JALVINSACH" else DUAL if n=="DUAL as posted" else Z[n]
            if "DUAL as posted" in(a,b): from PIL import Image; DUAL=np.array(Image.open("analysis/dual-layers/dual-raw-769x769.png").convert("RGB")).astype(np.int16)
            A,B=g(a),g(b); h,v=min(A.shape[0],B.shape[0]),min(A.shape[1],B.shape[1]); r=laid(A[:h,:v],B[:h,:v],rng); print(f"{a} and {b}, {v} x {h}",("(known relatives)" if a in T and b in T and related(a,b) else ""),"|"," | ".join(f"{k}: {x[0]:.1f}, elsewhere middle {x[1]:.1f}, least {x[2]:.1f}{' PASSES' if x[3] else ''}" for k,x in r.items()),flush=True)
    if m=="control":
        big=[n for n in ("LOCK","BRILL","BROTHER","BROAD","PORT","RUN","CFO","GEN","LOYAL","NODE") if n in Z.files]; r=rng
        for s in ((25,25),(32,32),(64,64),(92,78),(100,100),(128,128),(188,191),(250,250),(248,500)):
            for w in (.1,.25,.5):
                k=0; t=0
                for _ in range(12):
                    a,b,c=r.choice(big,3,replace=False); f=lambda n:(lambda q:q[(y:=int(r.integers(0,q.shape[0]-s[0]+1))):y+s[0],(x:=int(r.integers(0,q.shape[1]-s[1]+1))):x+s[1]])(Z[n]) if Z[n].shape[0]>=s[0] and Z[n].shape[1]>=s[1] else None; A,H=f(a),f(b)
                    if A is None or H is None: continue
                    t+=1; B=np.where(A<0,-1,np.round((1-w)*A+w*np.maximum(H,0))).astype(int); q=laid(A,B,r,100); k+=q["A - B"][3]
                print(f"OURS, 3b: {s[1]} x {s[0]}, B = A with {w:.0%} of another picture mixed in: seen {k} of {t}",flush=True)
        H=Z["CFO"][:, :300].reshape(-1,3)
        for w in(1,3,7,15):
            k=0;t=0
            for a in ("PORT","RUN","NODE","BROTHER","BROAD","BRILL","LOCK","CLEAN","RAPID","FORM"):
                n=min(len(L[a]),len(H)); A=np.maximum(L[a][:n],0).astype(int); B=A^((H[:n]*w//15).astype(int)); t+=1; o=news(A^B,own[a],own[a]); k+=any(abs(i%300)<=1 or abs(i%300-300)<=1 for i,v in o.items() if v[1] or v[0]>8)
            print(f"OURS, 3a: two lists that differ by a hidden picture 300 wide, at {w}/15 of its strength: seen {k} of {t}",flush=True)
