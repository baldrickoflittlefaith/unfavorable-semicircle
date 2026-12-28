"""Which order are the points in? Share of random pairs of moments in the wrong order: 0 perfect, 0.5 shuffled."""
import numpy as np,itertools
U=np.load("analysis/locus-grid/work/U.npy"); P=np.load("analysis/locus-grid/work/piece.npy"); ok=~np.isnan(U[:,0]); U,P=U[ok],P[ok]; r=np.random.default_rng(0)
i,j=np.sort(r.integers(0,len(U),(2,150000)),0); m=i!=j; i,j=i[m],j[m]
def bad(k): return float(((k[i]>k[j])+.5*(k[i]==k[j])).mean())
def z(Q,lo,s,o,lev=5):
    q=((Q-lo)/s*2**lev).astype(int).clip(0,2**lev-1); k=np.zeros(len(Q),np.int64)
    for b in range(lev-1,-1,-1):
        for c in o: k=k<<1|(q[:,c]>>b&1)
    return k
def rows(Q,o):
    q=np.round(Q).astype(int); k=np.zeros(len(Q),np.int64)
    for c in o: k=k*1000+q[:,c]+500
    return k
for nm,Q,w in (("grid axes",U,4.),("red, green, blue",P/4.95,4.)):
    R=[];T=[]
    for fl in itertools.product((1,-1),repeat=3):
        q=Q*np.array(fl); a,b=np.percentile(q,[.1,99.9],axis=0)
        for o in itertools.permutations(range(3)): n="".join("+-"[fl[c]<0]+"012"[c] for c in o); R.append((bad(rows(q,o)),n)); T.append((bad(z(q,a,b-a,o)),n,fl,o,a,b-a))
    R.sort(); T.sort(key=lambda x:x[0]); print(nm,"| row by row best",[(round(x,3),n) for x,n in R[:2]],"| nearest box best",[(round(x[0],3),x[1]) for x in T[:4]])
    for x in T[:2]:
        q=Q*np.array(x[2]); v,_,_,o,lo,s=x; rr=np.random.default_rng(0)
        for t in range(500):
            g=w*.992**t+.05; l2,s2=lo+rr.normal(0,g,3)*(rr.random(3)<.5),s+rr.normal(0,g,3)*(rr.random(3)<.5); u=bad(z(q,l2,s2,o)) if (s2>2).all() else 1
            if u<v: v,lo,s=u,l2,s2
        print("   box tuned:",x[1],round(v,4),"start",(lo*x[2]).round(2),"size",s.round(2))
