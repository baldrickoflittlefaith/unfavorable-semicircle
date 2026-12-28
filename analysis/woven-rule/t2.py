"T2, T3, T4, T8: rules by pixel, by neighbours, and between the smooth pictures.   nice PY -B analysis/woven-rule/t2.py shares|smooth|trees|made > ..."
from lib import *
import itertools
from scipy.optimize import nnls
from sklearn.ensemble import HistGradientBoostingClassifier as HC, HistGradientBoostingRegressor as HR
from sklearn.metrics import roc_auc_score as auc
rng=np.random.default_rng(2)
def q3(a): return (a>64).astype(int)+(a>192)
def code(a): q=q3(a); return q[...,0]*9+q[...,1]*3+q[...,2]
def shares(a,b=32):
    s=a.shape[:2]; y,x=np.mgrid[:s[0],:s[1]]; w=s[1]//b+1; i=(y//b)*w+x//b; c=cls(s); k=code(a); n=i.max()+1; h=[np.bincount((i*27+k)[m],minlength=n*27).reshape(n,27).astype(float) for m in (c==0,c==3,(c==1)|(c==2),c<3)]; ok=h[1].sum(1)>=60; bl=np.arange(n)
    return [(v/np.maximum(v.sum(1,keepdims=True),1))[ok] for v in h],((bl//w+bl%w)%2)[ok],(bl//w)[ok],(bl%w)[ok]
RULES=[(m,p) for m in itertools.product((0,1,2),repeat=3) for p in itertools.permutations((0,1,2))]
def rulemat(m,p):
    M=np.zeros((27,27))
    for t in itertools.product((0,1,2),repeat=3): o=[m[t[p[i]]] for i in range(3)]; M[t[0]*9+t[1]*3+t[2],o[0]*9+o[1]*3+o[2]]=1
    return M
MATS=[rulemat(*r) for r in RULES]; tv=lambda p,t:np.abs(p-t).sum(1)/2
def name(r): v=(0,128,255); return "0,128,255 -> %d,%d,%d"%tuple(v[i] for i in r[0])+("" if r[1]==(0,1,2) else " channels "+"".join("RGB"[i] for i in r[1]))
def t8(n,a,move=0,verbose=True):
    (A,D,BC,F),k,by,bx=shares(a)
    if move: a2=a.copy(); c=cls(a.shape[:2]); a2[c==3]=np.roll(a,move,1)[c==3]; (_,D,_,_),_,_,_=shares(a2)
    floor=tv(BC,A).mean(); raw=tv(F,D).mean(); best=[]; e1=np.zeros(len(D)); e2=np.zeros(len(D)); ea=np.zeros(len(D))
    for f in (0,1):
        s=[tv(F[k==f]@M,D[k==f]).mean() for M in MATS]; i=int(np.argmin(s)); best.append((name(RULES[i]),np.argsort(s)[1])); e1[k!=f]=tv(F[k!=f]@MATS[i],D[k!=f])
        for T,X,e in ((D,F,e2),(A,BC,ea)): W=np.stack([nnls(np.r_[X[k==f],.02*np.eye(27)],np.r_[T[k==f][:,j],.02*np.eye(27)[j]])[0] for j in range(27)],1); P=X[k!=f]@W; e[k!=f]=tv(P/np.maximum(P.sum(1,keepdims=True),1e-9),T[k!=f])
    g=lambda e:(raw-e)/(raw-floor) if raw-floor>.004 else np.nan
    print(f"{n}{' MOVED '+str(move) if move else ''} | raw {raw:.4f} | floor (A) {floor:.4f}, by any table {ea.mean():.4f} | best of 162 rules {e1.mean():.4f}, gap closed {g(e1.mean()):.2f} | any table {e2.mean():.4f}, gap closed {g(e2.mean()):.2f} | rules named: {best[0][0]}; {best[1][0]} (next: {name(RULES[best[0][1]])})",flush=True); return F,D,A,BC,k,by,bx
def fields(a,s): 
    q=np.concatenate([a/255,(a.max(2)>40)[...,None]*1.],2); c=cls(a.shape[:2]); return [smooth(q,c==i,s) for i in range(4)]
def r2(t,p): return 1-((t-p)**2).sum(0)/((t-t.mean(0))**2).sum(0)
def cubic(X): o=[np.ones(len(X))]; n=X.shape[1]; o+=[X[:,i] for i in range(n)]+[X[:,i]*X[:,j] for i in range(n) for j in range(i,n)]+[X[:,i]*X[:,j]*X[:,k] for i in range(n) for j in range(i,n) for k in range(j,n)]; return np.stack(o,1)
def t4(n,a,mask=None,trees=True):
    for s in (2,3):
        V=fields(a,s); y,x=np.mgrid[:a.shape[0],:a.shape[1]]; k,_=blocks(a.shape[:2]); sub=(y%2==0)&(x%2==0)
        if mask is not None: sub&=mask
        inn=(y%32>=6)&(y%32<26)&(x%32>=6)&(x%32<26)
        for t,(i,j) in {"first to second (A to D)":(0,3),"second to first (D to A)":(3,0),"ceiling (B to C)":(1,2),"ceiling (C to B)":(2,1)}.items():
            X,Y=V[i],V[j]; o=[]; P=np.zeros_like(Y); Q=np.zeros_like(Y)
            for f in (0,1):
                u=sub&inn&(k==f); v=sub&(k!=f); C=cubic(X[u]); W=np.linalg.solve(C.T@C+.5*np.eye(C.shape[1]),C.T@Y[u]); P[v]=cubic(X[v])@W
                if trees:
                    for c in range(3): Q[...,c][v]=HR(max_iter=150,learning_rate=.06,min_samples_leaf=40).fit(X[u],Y[u][:,c]).predict(X[v])
            z=lambda p:" ".join("%5.2f"%e for e in r2(Y[sub],p[sub])[:3]); print(f"{n} | {s} pixels | {t} | as it is {z(X)} | cubic {z(P)}"+(f" | trees {z(Q)}" if trees else ""),flush=True)
def t3(n,a,mask=None):
    s=a.shape[:2]; F=feats(a,3).reshape(*s,-1); c=cls(s); c0=c
    for tn,k,mv in (("A (ceiling)",0,0),("D",3,0),("D moved 16",3,16)):
        b=np.roll(a,mv,1) if mv else a; o=[]
        for lv in (64,200):
            for ch in range(3):
                T=(b[...,ch]>lv); p=np.full(s,np.nan)
                for fit,sc in split(s,3):
                    u=fit&(c==k); v=sc&(c==k)
                    if mask is not None: u&=mask; v&=mask
                    if T[u].sum()<30 or (~T[u]).sum()<30: continue
                    p[v]=HC(max_iter=200,learning_rate=.05,max_leaf_nodes=15,min_samples_leaf=30,l2_regularization=1).fit(F[u],T[u]).predict_proba(F[v])[:,1]
                m=np.isfinite(p); o.append(auc(T[m],p[m]) if m.any() and 0<T[m].sum()<m.sum() else np.nan)
        print(f"{n} | {tn} | over 64: {o[0]:.3f} {o[1]:.3f} {o[2]:.3f} | over 200: {o[3]:.3f} {o[4]:.3f} {o[5]:.3f}",flush=True)
def noflag(): a=get("HARVEST top left"); y,x=np.mgrid[:a.shape[0],:a.shape[1]]; return ~((y>=30)&(y<142)&(x>=28)&(x<156))
def donor(a,b): c=cls(a.shape[:2]); return np.where((c==3)[...,None],b,a).astype(np.float32)
def made(a):
    from scipy.ndimage import uniform_filter as uf
    h,w=a.shape[:2]; y,x=np.mgrid[:h,:w].astype(float); warp=lambda yy,xx:np.stack([mc(a[...,i],[yy,xx],order=1,mode="reflect") for i in range(3)],2); sh=np.clip(9*a-8*(9*np.stack([uf(a[...,i],3,mode="reflect") for i in range(3)],2)-a)/8,0,255)
    return {"inversion":255-a,"channels exchanged":a[...,[2,0,1]],"under 192 becomes 0":np.where(a<192,0,a),"sharpened, cut off":sh,"gain 1.6 less 60":np.clip(1.6*a-60,0,255),"moved 1.3":warp(y+1.3,x),"size 1.02":warp((y-h/2)*1.02+h/2,(x-w/2)*1.02+w/2)}
if __name__=="__main__":
    w=sys.argv[1]; P={k:get(k) for k in BOX}
    if w=="shares":
        for k,a in P.items(): t8(k,a); t8(k,a,64)
        a=P["GOLDEN bottom right"]; t8("GOLDEN bottom right, rows 0-159",a[:160]); t8("GOLDEN bottom right, rows 160-287",a[160:])
        for k,a in PLAIN.items(): t8("ordinary: "+k,a)
        print("GOLDEN, '128 becomes 0' by row and column of blocks: raw, rule, floor")
        i=RULES.index(((0,0,2),(0,1,2)))
        for k in ("GOLDEN top left","GOLDEN bottom right"):
            (A,D,BC,F),_,by,bx=shares(P[k]); r,e,f=tv(F,D),tv(F@MATS[i],D),tv(BC,A)
            for t,v in (("row",by),("column",bx)): print(k,t," ".join("%d: %.3f %.3f %.3f;"%(j,r[v==j].mean(),e[v==j].mean(),f[v==j].mean()) for j in np.unique(v)))
        # rule fitted on one panel, used on the others
        print("ONE RULE FOR ALL: '128 becomes 0' everywhere: raw, rule, floor"); 
        for k in P: (A,D,BC,F),_,_,_=shares(P[k]); print("  ",k,"%.4f %.4f %.4f"%(tv(F,D).mean(),tv(F@MATS[i],D).mean(),tv(BC,A).mean()))
    if w=="smooth":
        for k,a in P.items(): t4(k,a)
        t4("HARVEST without the rectangle",P["HARVEST top left"],noflag())
        for k in ("GOLDEN top left","GOLDEN bottom right"): t4(k+", first with 128 made 0",np.where((cls(P[k].shape[:2])<3)[...,None]&(P[k]<192)&(P[k]>64),0,P[k]))
        for k in ("HARVEST bottom","RAPID","LOCK"): t4("ordinary: "+k,PLAIN[k],trees=False)
    if w=="trees":
        for k,a in P.items(): t3(k,a)
        t3("HARVEST without the rectangle",P["HARVEST top left"],noflag())
        t3("wrong pair: HARVEST with D of GOLDEN top left",donor(P["HARVEST top left"][:,:372],P["GOLDEN top left"][:318,:372]))
        t3("ordinary: RAPID",PLAIN["RAPID"][:384,:384])
    if w=="made":
        import t1
        for k in ("RAPID","HARVEST bottom","LOCK","GOLDEN bottom left"):
            a=(PLAIN[k] if k in PLAIN else P[k])[:300,:384]; a=a[:a.shape[0]//2*2]
            for n,b in made(a).items():
                d=donor(a,b); f,g=t1.maps(d,3); print("MADE HERE",k,n,"| T1 shift %.2f %.2f likeness %.3f, unmoved %.3f"%t1.peak(t1.corr(f[...,3],g[...,3],(0,a.shape[0],0,a.shape[1]))),flush=True)
                if n=="size 1.02": t1.study("MADE HERE "+k+" "+n,d)
                if n not in ("moved 1.3","size 1.02"): t4("MADE HERE "+k+" "+n,d,trees=False); t8("MADE HERE "+k+" "+n,d)
