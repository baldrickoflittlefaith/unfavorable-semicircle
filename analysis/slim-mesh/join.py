"""Test 15b.  PYTHON -B analysis/slim-mesh/join.py SCRATCH [shuffle]"""
import sys; o=sys.argv[1]
import numpy as np,pickle
from collections import defaultdict,Counter
sh=len(sys.argv)>2; P=14130; T=(np.arange(2,2+P)%P).reshape(-1,3); S=np.load(o+"/S.npy"); lab=np.load(o+"/lab14.npy")
if sh: r=np.random.default_rng(1).permutation(len(T)); T=T.copy(); T[:,2]=T[r,2]
L=lab[T]; ng=int(lab.max())+1; mem=[[] for _ in range(ng)]; [mem[g].append(x) for x,g in enumerate(lab)]
# mean score between groups, by sums over members
idx=np.argsort(lab,kind="stable"); cnt=np.bincount(lab); st=np.r_[0,np.cumsum(cnt)][:-1]; G=np.zeros((ng,ng),"f4")
for a in range(0,ng,200): 
    w=range(a,min(ng,a+200)); G[a:a+200]=np.stack([np.add.reduceat(S[mem[g]].astype("f4").sum(0)[idx],st) for g in w])/(cnt[a:a+200,None]*cnt[None])
G=np.clip(G*1.3,-20,25); np.fill_diagonal(G,25); sim=[np.where(G[g]>6)[0] for g in range(ng)]; print("similar groups per group",np.mean([len(s)-1 for s in sim]).round(2))
R=[lambda p:p,lambda p:(p[2],p[0],p[1]),lambda p:(p[1],p[2],p[0])]
add=lambda p,ax,s:tuple(p[i]+(s if i==ax else 0) for i in range(3)); plus=lambda p,q:(p[0]+q[0],p[1]+q[1],p[2]+q[2]); minus=lambda p,q:(p[0]-q[0],p[1]-q[1],p[2]-q[2])
F=defaultdict(list); [F[L[t,0]].append(t) for t in range(len(L))]
at={};pend={};tri={};clash0=0
for A,ts in F.items():
    left=set(ts)
    while left:
        t0=left.pop(); ax={t0:0}; q=[t0]
        while q:
            t=q.pop()
            for u in list(left):
                if L[u,2]==L[t,2]: ax[u]=ax[t]
                elif L[u,1]==L[t,2]: ax[u]=(ax[t]+1)%3
                elif L[t,1]==L[u,2]: ax[u]=(ax[t]-1)%3
                else: continue
                left.discard(u); q.append(u)
        d={A:(0,0,0)}; e=[]; Cs={L[t,2] for t in ax}
        for t,a in ax.items(): d.setdefault(L[t,2],add((0,0,0),a,1))
        for t,a in ax.items():
            b=L[t,1]
            if b in d: continue
            two=any(L[u,2]==L[t,2] and L[u,1] in Cs for u in ax if u!=t); k=(add((0,0,0),(a-1)%3,1),add((0,0,0),(a-1)%3,-1))
            if two: d[b]=k[1]
            else: e.append((b,*k))
        i=len(at); at[i]=d; pend[i]=e; tri[i]=[(t,a) for t,a in ax.items()]
own=defaultdict(set)
for i,d in at.items():
    for g in d: own[g].add(i)
    for b,_,_ in pend[i]: own[b].add(i)
cell={i:defaultdict(list) for i in at}
for i,d in at.items(): [cell[i][p].append(g) for g,p in d.items()]
orient={i:[(i,0,(0,0,0))] for i in at}   # fans in each patch with turn and shift
def fit(i,j):
    "best placing of patch j on patch i"
    v=Counter(); A,B=at[i],at[j]
    src=[(h,(p,)) for h,p in B.items()]+[(b,(k,l)) for b,k,l in pend[j]]
    for h,ps in src:
        for g in sim[h]:
            for q in ((A[g],) if g in A else ()):
                for p in ps:
                    for r in range(3): v[(r,minus(q,R[r](p)))]+=1
    for b,k,l in pend[i]:
        for g in sim[b]:
            if g in B:
                for q in (k,l):
                    for r in range(3): v[(r,minus(q,R[r](B[g])))]+=1
    out=[]
    for (r,s),n in v.most_common(12):
        e=0.
        for h,p in B.items():
            k=plus(R[r](p),s); 
            if h in A: e+=25 if A[h]==k else -30
            elif k in cell[i]: e+=max(float(G[h,g]) for g in cell[i][k])
        for b,k,l in pend[j]:
            x=[plus(R[r](z),s) for z in (k,l)]
            if b in A: e+=25 if A[b] in x else -30
            else: e+=max([0.]+[float(G[b,g]) for z in x for g in cell[i].get(z,())])
        for b,k,l in pend[i]:
            if b in B: e+=25 if plus(R[r](B[b]),s) in (k,l) else -30
        out.append((e,r,s))
    out.sort(key=lambda z:-z[0]); return out
def join(i,j,r,s):
    for h,p in at[j].items():
        k=plus(R[r](p),s)
        if h not in at[i]: at[i][h]=k; cell[i][k].append(h)
        own[h].discard(j); own[h].add(i)
    pend[i]+=[(b,plus(R[r](k),s),plus(R[r](l),s)) for b,k,l in pend[j]]; [ (own[b].discard(j),own[b].add(i)) for b,_,_ in pend[j]]
    for f,r2,s2 in orient[j]: orient[i].append((f,(r+r2)%3,plus(R[r](s2),s)))
    # settle pending signs
    e=[]
    for b,k,l in pend[i]:
        if b in at[i]: continue
        x=[max([0.]+[float(G[b,g]) for g in cell[i].get(z,())]) for z in (k,l)]
        if abs(x[0]-x[1])>=12: z=k if x[0]>x[1] else l; at[i][b]=z; cell[i][z].append(b)
        else: e.append((b,k,l))
    pend[i]=e; del at[j],pend[j],cell[j],orient[j]
for sweep in range(40):
    n0=len(at)
    for need,lead in ((60,25),(35,15)):
        for i in sorted(at,key=lambda i:-len(at[i])):
            if i not in at: continue
            again=True
            while again:
                again=False; near=Counter()
                for g in list(at[i])+[b for b,_,_ in pend[i]]:
                    for h in sim[g]:
                        for j in own[h]:
                            if j!=i: near[j]+=1
                for j,n in near.most_common():
                    if n<2 or j not in at: continue
                    f=fit(i,j)
                    if f and f[0][0]>=need and f[0][0]-(f[1][0] if len(f)>1 else 0)>=lead: join(i,j,*f[0][1:]); again=True
                if len(at[i])<30: again=False
    big=sorted((len(d) for d in at.values()),reverse=True); print("sweep",sweep,"patches",len(at),"largest",big[:8],flush=True)
    if len(at)==n0: break
tot=lambda i:sum(len(tri[f]) for f,_,_ in orient[i])
for i in sorted(at,key=lambda i:-len(at[i]))[:3]:
    ok=bad=0
    for f,r,s in orient[i]:
        for t,a in tri[f]:
            z=plus(R[r]((0,0,0)),s); x=(a+r)%3
            for g,ks in ((L[t,0],(z,)),(L[t,2],(add(z,x,1),)),(L[t,1],(add(z,(x-1)%3,1),add(z,(x-1)%3,-1)))):
                if g in at[i]: ok+=at[i][g] in ks; bad+=at[i][g] not in ks
    co=[float(G[a,b]) for v in cell[i].values() for n,a in enumerate(v) for b in v[:n]]; diff=[float(G[a,b]) for a,b in zip(*[np.random.default_rng(0).permutation(list(at[i])) for _ in (0,1)][:2])] if 0 else []
    pos=np.array(list(at[i].values())); print(f"patch: groups {len(at[i])}, cells {len(cell[i])}, triangles {tot(i)}, places agreeing {ok}, not {bad} ({ok/max(ok+bad,1):.4f}); two groups in a cell {len(co)}, over 0: {np.mean(np.array(co)>0) if co else 0:.3f}; size of the box {(np.ptp(pos,axis=0)+1).tolist()}")
if not sh: pickle.dump((at,cell,orient,tri,L,lab),open(o+"/join.pkl","wb"))
