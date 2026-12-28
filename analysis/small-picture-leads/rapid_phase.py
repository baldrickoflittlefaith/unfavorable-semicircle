"""Question 1, added: at which column does a pixel begin in each row of RAPID's bar?  python -B rapid_phase.py > rapid_phase.txt"""
import numpy as np
R=np.fromfile("viewer/composites/one-offs/rapid.rgb",np.uint8).reshape(-1,3)[1:].reshape(500,500,3)[...,0].astype(float)
def phase(x):
    E=np.abs(x[3:]-x[:-3]); q=[]
    for p in range(3): e=E[p:]; e=e[:len(e)//3*3].reshape(-1,3).sum(1); q.append((e**2).sum())
    o=np.argsort(q)[::-1]; return int(o[0]),q[o[0]]/max(q[o[1]],1),E.max()
P=[phase(R[r,:76]) for r in range(420)]
print("row: phase, margin, largest change"); print("\n".join("%d: %d %.2f %d"%(r,*P[r]) for r in range(46)))
for a,b in ((0,23),(23,46),(46,92)):
    u=[(r-a,P[r][0]) for r in range(a,b) if P[r][1]>=1.3 and P[r][2]>15]; r,p=np.array(u).T; res=[]
    for k in range(3): res.append((max(((p0-k*r)%3==p).sum() for p0 in range(3)),k))
    print("rows %d to %d: %d rows with a margin; plain rule, phase falling by k a row: "%(a,b-1,len(u)),[(k,int(v)) for v,k in res])
    best=[]
    for L in range(77,1601):
        v=max(((-((p0+55*r)%L))%3==p).sum() for p0 in range(L)); best.append((v,L))
    best.sort(key=lambda t:(-t[0],t[1])); print("   step 55 with line length L, rows that fit:",[(L,int(v)) for v,L in best[:14]],"L = 148: %d, 444: %d"%(dict((l,v) for v,l in best)[148],dict((l,v) for v,l in best)[444]))
    rng=np.random.default_rng(1); print("   random phases, plain rule with k = 1: 99%% %d of %d"%(np.quantile([max(((p0-r)%3==rng.integers(0,3,len(r))).sum() for p0 in range(3)) for _ in range(2000)],.99),len(r)))
