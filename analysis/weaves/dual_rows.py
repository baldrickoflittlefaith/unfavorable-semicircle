"Is the striped second picture in GOLDEN's top right DUAL itself?   python -B analysis/weaves/dual_rows.py PICS.npz"
import numpy as np, sys
Z=np.load(sys.argv[1]); G=Z["GOLDEN-2022"].astype(int); D=Z["DUAL"].astype(float); rng=np.random.default_rng(3)
near=lambda a,c:(np.abs(a-np.array(c)).max(-1)<=4)
Y,X=np.mgrid[:769,:769]; grid=(Y%2==1)&(X%2==1); col={"dark red":(128,0,0),"olive":(95,96,32),"orange":(192,127,64),"red":(255,1,1)}
def fit(s,U):
    A=np.c_[U,np.ones(len(U))]; r=s-A@np.linalg.lstsq(A,s,rcond=None)[0]; return 1-(r**2).sum()/((s-s.mean())**2).sum()
DR={h:np.array([D[y,h].mean(0) for y in range(769)]) for h in ("L","R","A") for h in [dict(L=slice(0,384),R=slice(386,769),A=slice(0,769))[h]] } if 0 else {"L":D[:,:384].mean(1),"R":D[:,386:].mean(1),"A":D.mean(1)}
print("R1. part | what is counted | fit of the row shares to DUAL's three colours in the same rows | best of all other shifts (how many shifts, how many beat it)")
for n,y0,y1,x0,x1,side in (("top right, rows 170-271",170,272,386,769,"R"),("top right, rows 272-375",272,376,386,769,"R"),("top right, all rows",0,376,386,769,"R"),("top left",0,376,0,384,"L"),("bottom left",386,674,0,384,"L"),("bottom right",386,674,386,769,"R"),("strip",676,769,0,769,"A")):
    for w,m in (("grid",grid),("rest, odd rows",(Y%2==1)&~grid),("rest, even rows",Y%2==0)):
        ys=np.array([y for y in range(y0,y1) if m[y,x0:x1].any()]); q=G[:,x0:x1]
        for c in ("lit","dark red","olive"):
            hit=(q.max(2)>24) if c=="lit" else near(q,col[c]); s=np.array([hit[y][m[y,x0:x1]].mean() for y in ys])
            if (s>.02).sum()<15 or s.std()<.01: continue
            U=DR[side]; f=fit(s,U[ys]); z=[fit(s,U[ys+d]) for d in range(-ys[0],769-ys[-1]) if d]; print(n,"|",w,",",c,"| %.3f | %.3f (%d, %d)"%(f,max(z),len(z),sum(v>=f for v in z)))
print("R2. inside the rows of the top right, grid places"); q=G[1:376:2,387:769:2]; d=D[1:376:2,387:769:2]; cls=np.full(q.shape[:2],-1)
for i,c in enumerate(col): cls[near(q,col[c])]=i
rows=[i for i in range(85,188) if (np.bincount(cls[i][cls[i]>=0],minlength=4)>=12).sum()>=2]; print("   rows with two colours:",len(rows),"places",sum((cls[i]>=0).sum() for i in rows))
full=D[1:376:2,:]
def inside(k):
    R=[]
    for c in range(4):
        a=[];b=[]
        for i in rows:
            ok=cls[i]>=0; x=387+2*np.flatnonzero(ok); u=full[i][(x+k)%769]; t=(cls[i][ok]==c)*1.; 
            if t.std()==0: continue
            a.append(t-t.mean()); b.append(u-u.mean(0))
        a=np.concatenate(a);b=np.concatenate(b); R.append(np.sqrt(max(0,1-((a-b@np.linalg.lstsq(b,a,rcond=None)[0])**2).sum()/(a**2).sum())) if len(a) else 0)
    return R
r0=inside(0); z=np.array([inside(int(k)) for k in rng.integers(5,764,200)])
for i,c in enumerate(col): print("   %s: likeness inside rows %.3f, best of 200 slides along %.3f"%(c,r0[i],z[:,i].max()))
print("R3. colour rule learnt on every second grid row, tried on the others (5 classes with black; nearest 15 places in DUAL's colour)")
lab=cls.copy(); lab[(q.max(2)<=24)]=4; from scipy.spatial import cKDTree
def rule(dy,dx=0):
    e=D[(np.arange(1,376,2)+dy)%769][:,(np.arange(387,769,2)+dx)%769]; tr=np.arange(188)%2==0; ok=lab>=0; a,la=e[tr][ok[tr]],lab[tr][ok[tr]]; b,lb=e[~tr][ok[~tr]],lab[~tr][ok[~tr]]
    p=rng.permutation(len(b))[:4000]; _,i=cKDTree(a).query(b[p],15); v=np.array([np.bincount(t,minlength=5).argmax() for t in la[i]]); return (v==lb[p]).mean()
print("   in place %.3f | slid down by 60 other amounts: best %.3f, mean %.3f | commonest class alone %.3f"%(rule(0),*(lambda z:(max(z),np.mean(z)))([rule(int(k)) for k in rng.integers(20,740,60)]),np.bincount(lab[lab>=0]).max()/(lab>=0).sum()))
u=d[(lab>=0)&(np.arange(188)[:,None]>=0)]; 
for i,c in enumerate(list(col)+["black"]): 
    m=lab==i; print("   GOLDEN %-8s: %5d places; DUAL there: 5%% %s, middle %s, 95%% %s"%(c,m.sum(),*[np.percentile(d[m],t,axis=0).astype(int).tolist() for t in (5,50,95)]))
