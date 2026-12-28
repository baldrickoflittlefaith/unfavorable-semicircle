"""Which order are a shape's points in? Scores the list in CHECKS.txt.  Usage: orders.py OUT.tsv [NAME ... | main | others]"""
import sys,itertools,time; sys.path.insert(0,"analysis/point-order")
import numpy as np
from shapes_in_order import *
from scipy.spatial import ConvexHull,cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
W48=[(fl,o) for fl in itertools.product((1,-1),repeat=3) for o in itertools.permutations(range(3))]
nm=lambda fl,o:"".join("+-"[fl[c]<0]+"abc"[c] for c in o)
def pairs(n,m=200000):
    r=np.random.default_rng(0); i,j=np.sort(r.integers(0,n,(2,m)),0); k=i!=j; return i[k],j[k]
def bad(k,I): i,j=I; a,b=k[i],k[j]; return float(((a>b)+.5*(a==b)).mean())
def two(k,I): b=bad(k,I); return min(b,1-b)
def spread(x):
    x=x.astype(np.int64); x=(x|x<<16)&0x30000FF; x=(x|x<<8)&0x300F00F; x=(x|x<<4)&0x30C30C3; return (x|x<<2)&0x9249249
def q5(U,lev=5): return (U*2**lev).astype(np.int64).clip(0,2**lev-1)
def morton(U,lev=5): q=q5(U,lev); return spread(q[:,0])<<2|spread(q[:,1])<<1|spread(q[:,2])
def rows(U): q=q5(U); return (q[:,0]<<5|q[:,1]).astype(float)+U[:,2].clip(0,.9999)
def hilbert(U,b=5):
    X=q5(U,b).T.copy(); Q=1<<b-1
    while Q>1:
        P=Q-1
        for i in range(3): m=(X[i]&Q)>0; t=(X[0]^X[i])&P; X[0]=np.where(m,X[0]^P,X[0]^t); X[i]=np.where(m,X[i],X[i]^t)
        Q>>=1
    X[1]^=X[0]; X[2]^=X[1]; t=np.zeros_like(X[0]); Q=1<<b-1
    while Q>1: t=np.where(X[2]&Q,t^(Q-1),t); Q>>=1
    X^=t; return spread(X[0])<<2|spread(X[1])<<1|spread(X[2])
def orient(U,fl,o): return np.where(np.array(fl)>0,U,1-U)[:,list(o)]
def kd(Q,o=None,lev=15):
    """k-d tree place of every point. Q already turned and flipped; o None = widest axis each time"""
    n=len(Q); Q=Q+np.random.default_rng(5).uniform(-1e-6,1e-6,Q.shape); g=np.zeros(n,np.int64); R=np.argsort(np.argsort(Q,0),0)
    for l in range(lev):
        G=1<<l; c=np.bincount(g,minlength=G)
        if o is None:
            w=np.zeros((G,3))
            for a in range(3):
                hi=np.full(G,-1e9); lo=np.full(G,1e9); np.maximum.at(hi,g,Q[:,a]); np.minimum.at(lo,g,Q[:,a]); w[:,a]=hi-lo
            ax=w.argmax(1)[g]; v=R[np.arange(n),ax]
        else: v=R[:,o[l%3]]
        s=np.argsort(g*n+v); st=np.r_[0,np.cumsum(c)][:-1]; pos=np.empty(n,np.int64); pos[s]=np.arange(n)-st[g[s]]; g=g*2+(pos>=(c[g]+1)//2)
    return g
def rot(v):
    t=np.linalg.norm(v); 
    if t<1e-12: return np.eye(3)
    k=v/t; K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
def smallbox(P):
    r=np.random.default_rng(1); c=np.median(P,0); lo,hi=np.percentile(P,[.1,99.9],0); T=P[((P>=lo)&(P<=hi)).all(1)]
    try: H=T[ConvexHull(T).vertices]
    except Exception: H=T
    vol=lambda R:np.prod(np.maximum(np.ptp(H@R.T,0),.5)); C=[]
    for t in range(400): R=np.linalg.qr(r.normal(size=(3,3)))[0] if t else np.eye(3); C.append((vol(R),t,R))
    C.sort(key=lambda x:x[:2]); out=[]
    for v,_,R in C[:5]:
        w=.2
        for t in range(400):
            R2=rot(r.normal(0,w,3))@R; v2=vol(R2); w*=.99
            if v2<v: v,R=v2,R2
        out.append((v,R))
    return min(out,key=lambda x:x[0])[1]
def tune(P,R,lo,s,fl,o,f,I,turn,n=400):
    r=np.random.default_rng(0); L=s.max(); lo,s=lo.copy(),s.copy(); g=lambda R,lo,s:bad(f(orient((P@R.T-lo)/s,fl,o)),I); b=g(R,lo,s)
    for t in range(n):
        w=.06*L*.99**t+.001*L; l2,s2=lo+r.normal(0,w,3)*(r.random(3)<.5),s+r.normal(0,w,3)*(r.random(3)<.5); R2=rot(r.normal(0,w/L*2,3))@R if turn and r.random()<.5 else R
        if (s2<.3*s).any(): continue
        if R2 is not R: c=lo+s/2; l2=l2+(R2@R.T@c-c)
        v=g(R2,l2,s2)
        if v<b: b,R,lo,s=v,R2,l2,s2
    return b,R,lo,s
def light(P):
    r,g,b=P.T; mx,mn=P.max(1),P.min(1); d=np.maximum(mx-mn,1e-9); h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))
    return {"brightness":.299*r+.587*g+.114*b,"sum":r+g+b,"hue":h,"hue, half turned":(h+3)%6,"saturation":d/np.maximum(mx,1)}
def mesh(P):
    p=P[np.linspace(0,len(P)-1,min(8000,len(P))).astype(int)]; rng=np.random.default_rng(0); _,j=cKDTree(p+rng.normal(0,1e-3,p.shape)).query(p,7); n=len(p)
    A=csr_matrix((np.ones(n*7),(np.repeat(np.arange(n),7),j.ravel())),shape=(n,n)); d=dijkstra(A,directed=False,indices=0,unweighted=True); d[np.isinf(d)]=1e9; return two(d,pairs(n))
def test(P0,full=True,frames={}):
    """returns list of (kind, version, box, score, setting)"""
    n0=len(P0); P=P0[np.linspace(0,n0-1,min(60000,n0)).astype(int)]; I=pairs(len(P)); out=[]
    F={"straight":np.eye(3)}
    if full: F["tilted"]=smallbox(P); F.update(frames)
    for bn,R in F.items():
        Q=P@R.T; a,b=np.percentile(Q,[.1,99.9],0); s=np.maximum(b-a,1.); U=(Q-a)/s
        for kn,ff in (("1a middle of box",morton),("2 hilbert",hilbert),("3 rows",rows)):
            v,fl,o=min((bad(ff(orient(U,fl,o)),I),fl,o) for fl,o in W48); out.append((kn,nm(fl,o)+" plain",bn,v,""))
            if full: v,R2,l,s2=tune(P,R,a,s,fl,o,ff,I,bn!="straight"); out.append((kn,nm(fl,o)+" tuned",bn,v,"corner %s size %s turn %s"%(l.round(1).tolist(),s2.round(1).tolist(),R2.round(3).tolist() if bn!="straight" else "none")))
        Z=(Q-a)/s.max()
        L=[(bad(kd(Z*np.array(fl),o),I),nm(fl,o)) for fl,o in W48] if full else [(bad(kd(Z*np.array(fl),o,9),I),nm(fl,o)) for fl,o in W48]
        v,n=min(L); out.append(("1c middle point",n+" in turn",bn,v,""))
        v,fl=min((bad(kd(Z*np.array(fl),None,15 if full else 9),I),fl) for fl in itertools.product((1,-1),repeat=3)); out.append(("1c middle point",nm(fl,(0,1,2))+" widest",bn,v,""))
    U=P/256; v,fl,o=min((bad(morton(orient(U,fl,o)),I),fl,o) for fl,o in W48); out.append(("1b middle of 0-255",nm(fl,o),"cube",v,""))
    for k,x in light(P).items(): out.append(("4 light",k,"",two(x,I),""))
    a,b=np.percentile(P,[.1,99.9],0); C={"centre":(a+b)/2,"first point":P[0]}
    for c in itertools.product((0,1),repeat=3): C["corner "+"".join(map(str,c))]=np.where(c,b,a)
    for k,c in C.items(): out.append(("5 distance",k,"",two(((P-c)**2).sum(1),I),""))
    out.append(("6 mesh","from first point","",mesh(P),""))
    i,j=I; return out,float(np.linalg.norm(np.diff(P0,axis=0),axis=1).mean()/np.linalg.norm(P[i]-P[j],axis=1).mean()),n0
if __name__=="__main__":
    out=sys.argv[1]; A=sys.argv[2:]; O=others()
    full=A!=["others"]; names=MAIN if A==["main"] else list(O) if A==["others"] else A
    f=open(out,"w"); f.write("shape\tpoints\tstep\tkind\tversion\tbox\tscore\tsetting\n")
    for n in names:
        t=time.time(); P=load(n); fr={}
        if len(P)<1000: print(n,"skipped: only",len(P),"points that are not near-black",flush=True); continue
        if n=="locus-piece" or n.startswith("locus-copy"): G=np.load("analysis/locus-grid/work/G.npy"); G=G/np.linalg.norm(G,axis=1)[:,None]; u,_,v=np.linalg.svd(G); fr={"grid axes":u@v}
        T,st,m=test(P,full,fr)
        for x in T: f.write("%s\t%d\t%.4f\t%s\t%s\t%s\t%.4f\t%s\n"%(n,m,st,*x))
        f.flush(); best={}
        for x in T:
            k=x[0][0]
            if k not in best or x[3]<best[k][3]: best[k]=x
        B=sorted(best.values(),key=lambda x:x[3]); print("%-22s %7d step %.3f | "%(n,m,st)+" | ".join("%s %s %s %.3f"%(x[0],x[1],x[2],x[3]) for x in B[:3]),"| %.0fs"%(time.time()-t),flush=True)
