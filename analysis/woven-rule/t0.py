"T0. Is the second picture just the first at another phase?   nice PY -B analysis/woven-rule/t0.py > analysis/woven-rule/t0.txt"
from lib import *
rng=np.random.default_rng(1)
def r2(t,p): return 1-((t-p)**2).sum(0)/((t-t.mean(0))**2).sum(0)
def run(a,donor=None):
    s=a.shape[:2]; c=cls(s); _,bid=blocks(s); out=[]
    b=a if donor is None else np.where((c==3)[...,None],donor,a)
    for r in (1,3,5):
        F=feats(a,r).reshape(*s,-1)/255; F=np.concatenate([F,np.ones((*s,1),np.float32)],2); P={"A":np.zeros_like(a),"D":np.zeros_like(a),"Dself":np.zeros_like(a)}
        for fit,sc in split(s,r):
            for n,k in (("A",0),("Dself",3)):
                m=fit&(c==k); X=F[m]; W=np.linalg.solve(X.T@X+3*np.eye(X.shape[1]),X.T@b[m]); P[n][sc]=F[sc]@W
        P["D"]=P["A"]; res={n:r2(b[c==k],P[n][c==k]) for n,k in (("A",0),("D",3),("Dself",3))}
        # spread by blocks
        u=np.unique(bid); z=[]; e={n:(np.array([((b-P[n])**2)[(bid==i)&(c==k)].sum(0) for i in u]),np.array([((b-b[c==k].mean(0))**2)[(bid==i)&(c==k)].sum(0) for i in u])) for n,k in (("A",0),("D",3))}
        for _ in range(200): i=rng.integers(0,len(u),len(u)); z.append((1-e["D"][0][i].sum(0)/e["D"][1][i].sum(0))/(1-e["A"][0][i].sum(0)/e["A"][1][i].sum(0)))
        out.append((r,res,np.percentile(z,[5,95],axis=0)))
    return out
def show(n,a,donor=None):
    for r,q,z in run(a,donor):
        f=lambda v:" ".join("%5.2f"%x for x in v); print(f"{n} | radius {r} | A {f(q['A'])} | D by the model of A {f(q['D'])} | D by its own model {f(q['Dself'])} | D/A {f(q['D']/q['A'])} (blocks: {f(z[0])} to {f(z[1])})",flush=True)
if __name__=="__main__":
    print("R2 on held-out blocks, red green blue")
    for k in BOX: show(k,get(k))
    a=get("HARVEST top left"); show("HARVEST top left, flag only",a[38:136,36:150])
    print("ORDINARY PICTURES")
    for k,a in PLAIN.items(): show(k,a)
    print("SECOND PICTURE OF ANOTHER WEAVE")
    P={k:get(k) for k in BOX}
    for k in BOX:
        for j in BOX:
            if j!=k and j!="GOLDEN bottom left" and k!="GOLDEN bottom left": h,w=[min(P[k].shape[i],P[j].shape[i]) for i in (0,1)]; show(f"{k} with D of {j}",P[k][:h,:w],P[j][:h,:w])
    print("SHARES OF THE COMMONEST COLOURS, A and D")
    for k,a in P.items():
        c=cls(a.shape[:2]); q=(a.astype(int)+(16 if k[0]=="H" else 0))//(32 if k[0]=="H" else 1); u,n=np.unique(q[c<3],axis=0,return_counts=True); m=32 if k[0]=="H" else 1
        print(k,"; ".join("%s A %.4f D %.4f"%(tuple(int(v)*m for v in t),(q[c==0]==t).all(1).mean(),(q[c==3]==t).all(1).mean()) for t in u[np.argsort(-n)[:14]]))
