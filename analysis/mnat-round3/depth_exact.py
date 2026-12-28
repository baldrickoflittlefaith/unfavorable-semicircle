"""1r, second run: the numbering of the 100 files for which f(n)-f(n-55)+f(n-34) is 0 or -1 modulo 100 at every triple.  Use: python3 -B depth_exact.py CIRCLE.npy FILES_OUT.txt > depth_exact.txt"""
import sys; sys.path.insert(0,"analysis/mnat-round3"); import numpy as np; from net import run,M; Q=100; g=np.random.default_rng(3)
def trip(v,i=55,j=34): t=np.arange(max(i,j),len(v)); t=t[(v[t]>=0)&(v[t-i]>=0)&(v[t-j]>=0)]; return v[t],v[t-i],v[t-j]
def bad(p,T): d=(p[T[0]]-p[T[1]]+p[T[2]])%Q; c=np.bincount(d,minlength=Q); s=c+np.roll(c,1); k=int(s.argmax()); return len(d)-int(s[k]),k      # best two neighbouring values k-1,k
def fit(p,T,rounds=60):
    o=np.argsort(p); b=bad(np.argsort(o),T)[0]
    for _ in range(rounds):
        best=(b,None)
        for i in range(Q):
            r=np.delete(o,i)
            for j in range(Q):
                if j==i: continue
                n=np.insert(r,j,o[i]); x=bad(np.argsort(n),T)[0]
                if x<best[0]: best=(x,n)
                if j>i: n=o.copy(); n[i],n[j]=n[j],n[i]; x=bad(np.argsort(n),T)[0]; best=(x,n) if x<best[0] else best
        if best[1] is None: break
        b,o=best; print("   broken",b,flush=True)
        if b==0: break
    p=np.argsort(o); _,k=bad(p,T); return (p-k)%Q,b
q=np.load(sys.argv[1]).astype(int); at,v=q[:Q],q[Q:]
w=np.array([int(x)*Q//M for x in run(1234567890,len(v))]); w[v<0]=-1; o=list(range(Q))
for _ in range(5): x=o.pop(int(g.integers(0,Q))); o.insert(int(g.integers(0,Q)),x)
p,b=fit((np.argsort(o)+17)%Q,trip(w)); print("control, made series, 5 pieces moved, turned by 17: broken at the end",b,"; pieces at their true number",int((p==np.arange(Q)).sum()),flush=True)
T=trip(v); p,b=fit(at,T); print("DEPTH: triples",len(T[0]),"broken at the end",b); o=np.argsort(p); print("pieces of the files 0 to 99:",[int(k)+1 for k in o])
K=[[36,45,51,52,95,26,71,48,6,1],[18,82,30,97,13,68],[76,54,39,34],[56,64,38,60,50],[11,47]]; print("steps between the 22 known neighbours:",[[int(p[y-1]-p[x-1]) for x,y in zip(r,r[1:])] for r in K])
H=[tuple(a[h] for a in T) for h in (np.arange(len(T[0]))<len(T[0])//2,np.arange(len(T[0]))>=len(T[0])//2)]; print("broken in each half:",[bad(p,h)[0] for h in H],"; at distances 54 and 34 with this numbering:",bad(p,trip(v,54,34))[0],"of",len(trip(v,54,34)[0])); s=[]
for i in range(Q):
    n=p.copy(); j=int(np.flatnonzero(p==(p[i]+1)%Q)[0]); n[i],n[j]=n[j],n[i]; d=(n[T[0]]-n[T[1]]+n[T[2]])%Q; s.append(int(((d!=0)&(d!=Q-1)).sum()))
print("triples broken if two neighbours are exchanged: least",min(s),", middle",int(np.median(s))); open(sys.argv[2],"w").write(" ".join(str(int(p[x])) if x>=0 else "-1" for x in v)); np.save(sys.argv[2]+".npy",p)
