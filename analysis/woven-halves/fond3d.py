"FOND: is each half a shape in 3D?   nice python -B analysis/woven-halves/fond3d.py PICS.npz [halves.npz]   (halves.npz: the clean halves from pull.py; without it, the column split of analysis/weaves)"
import numpy as np, sys
from scipy.spatial import cKDTree as T
from scipy.ndimage import uniform_filter
R=np.random.default_rng(2); Z=np.load(sys.argv[1]); F=Z["FOND"].astype(float)
if len(sys.argv)>2: h=np.load(sys.argv[2]); half={"bands":h["A"].astype(float),"lines":h["B"].astype(float)}
else:
    r=F[30:220]-F[30:220].mean(0); band=np.array([np.median(i,0) for i in r]); s=np.array([np.corrcoef(r[:,x].ravel(),band.ravel())[0,1] for x in range(200)]); half={"bands":F[:,s>.5],"lines":F[:,s<=.5]}
half["whole"]=F
shuf=lambda p:np.stack([R.permutation(p[:,i]) for i in range(3)],1)
def close(p): return np.median(T(p).query(p,6)[0][:,5])
def dim(p,a=6.,b=24.):
    t=T(p); q=p if len(p)<6000 else p[R.choice(len(p),6000,False)]; r=np.geomspace(a,b,5); c=[t.query_ball_point(q,x,return_length=True).mean()-1 for x in r]; return np.polyfit(np.log(r),np.log(c),1)[0]
print("CLOSENESS and DIMENSION: 5th nearest, over shuffled (100 shuffles) | slope, slope of shuffled (10)")
def line(n,p):
    p=p+R.random(p.shape)*.5; a=close(p); S=[close(shuf(p)) for _ in range(100)]; d=dim(p); D=[dim(shuf(p)) for _ in range(10)]
    print("%-26s %6d points | %.2f / %.2f = %.2f (lowest shuffle %.2f) | %.2f, shuffled %.2f"%(n,len(p),a,np.mean(S),a/np.mean(S),min(S),d,np.mean(D)),flush=True)
for n,a in half.items(): line(n+", rows 30-219",a[30:220].reshape(-1,3)); line(n+", all rows",a.reshape(-1,3))
for k in ("~BREADTH-0","~LOCUS-0","DIAGONAL","LOCK","DUAL"):
    p=Z[k].reshape(-1,3).astype(float); p=p[p.min(1)>=0]; line("known: "+k,p[R.choice(len(p),18000,False)] if len(p)>18000 else p)
def r2(y,f): return 1-((y-f)**2).mean()/y.var()
print("\nNEIGHBOURS IN THE PICTURE, rows 30-219: median 3D distance / that of random pairs. HEIGHT MAP: share of spread foretold (1 = all), red green blue; luck in brackets")
for n,a in half.items():
    a=a[30:220]; p=a.reshape(-1,3); q=np.median(np.linalg.norm(p-p[R.permutation(len(p))],axis=1)); d=lambda u,v:np.median(np.linalg.norm(u-v,axis=2))/q
    print("%s: side by side %.2f, one above the other %.2f"%(n,d(a[:,1:],a[:,:-1]),d(a[1:],a[:-1])))
    def by_others(p,i): o=[j for j in range(3) if j!=i]; u=p[:,o]+R.random((len(p),2))*.5; k=T(u).query(u,11)[1]; m=k!=np.arange(len(p))[:,None]; return r2(p[:,i],(p[k,i]*m).sum(1)/m.sum(1))
    def by_place(b): return r2(b,(uniform_filter(b,3)*9-b)/8)
    def by_row(b): return r2(b,(b.sum(1,keepdims=True)-b)/(b.shape[1]-1))
    s=shuf(p); sa=s.reshape(a.shape); f=lambda v,w:" ".join("%.2f"%x for x in v)+" ("+" ".join("%.2f"%x for x in w)+")"
    print("   from the other two channels",f([by_others(p,i) for i in range(3)],[by_others(s,i) for i in range(3)]))
    print("   from the pixels around it  ",f([by_place(a[...,i]) for i in range(3)],[by_place(sa[...,i]) for i in range(3)]))
    print("   from its row alone         ",f([by_row(a[...,i]) for i in range(3)],[by_row(sa[...,i]) for i in range(3)]))
    c=lambda b:r2(b,(b.sum(0,keepdims=True)-b)/(len(b)-1)); print("   from its column alone      ",f([c(a[...,i]) for i in range(3)],[c(sa[...,i]) for i in range(3)]))
