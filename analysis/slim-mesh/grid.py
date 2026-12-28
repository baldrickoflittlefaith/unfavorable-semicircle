"""Test 15.  PYTHON -B analysis/slim-mesh/grid.py SCRATCH [shuffle]"""
import sys; o=sys.argv[1]
import numpy as np
from collections import defaultdict,Counter
P=14130; T=(np.arange(2,2+P)%P).reshape(-1,3); S=np.load(o+"/S.npy"); lab=np.load(o+"/lab14.npy"); 
if len(sys.argv)>2:   # control: triangles' third corners exchanged among triangles
    r=np.random.default_rng(1).permutation(len(T)); T=T.copy(); T[:,2]=T[r,2]
L=lab[T]; ng=lab.max()+1; mem=defaultdict(list); [mem[g].append(x) for x,g in enumerate(lab)]
Mc={}
def M(a,b):
    if a==b: return 25.
    k=(a,b) if a<b else (b,a)
    if k not in Mc: Mc[k]=float(np.clip(S[np.ix_(mem[a],mem[b])].astype("f4").mean()*1.3,-20,25))
    return Mc[k]
E=np.eye(3,dtype=int)
# pieces: triangles of one A joined through shared corners, with relative axis and known signs
pieces=[]
F=defaultdict(list); [F[L[t,0]].append(t) for t in range(len(L))]
for A,ts in F.items():
    left=set(ts)
    while left:
        t0=left.pop(); ax={t0:0}; st=[t0]
        while st:
            t=st.pop()
            for u in list(left):
                if L[u,2]==L[t,2]: ax[u]=ax[t]
                elif L[u,1]==L[t,2]: ax[u]=(ax[t]+1)%3
                elif L[t,1]==L[u,2]: ax[u]=(ax[t]-1)%3
                else: continue
                left.discard(u); st.append(u)
        Cs={L[t,2] for t in ax}; c2=Counter(L[t,2] for t in ax); q=[]
        for t,a in ax.items():
            s=1 if L[t,1] in Cs else (-1 if c2[L[t,2]]==2 and any(L[u,1] in Cs for u in ax if u!=t and L[u,2]==L[t,2]) else 0); q.append((t,L[t,1],L[t,2],a,s))
        pieces.append((A,q))
by=defaultdict(set)
for i,(A,q) in enumerate(pieces):
    by[A].add(i)
    for t,b,c,a,s in q: by[b].add(i); by[c].add(i)
add=lambda p,ax,s:tuple(p[i]+(s if i==ax else 0) for i in range(3))
def run(seed):
    at={}; cell=defaultdict(list); done={}
    def put(g,p):
        if g not in at: at[g]=p; cell[p].append(g); return True
        return False
    def ev(g,p):
        if g in at: return 25. if at[g]==p else -30.
        return max((M(g,h) for h in cell.get(p,())),default=0.) if p in cell else 0.
    def look(i):
        A,q=pieces[i]; hyp=set()
        if A in at: hyp|={(at[A],r) for r in range(3)}
        for t,b,c,a,s in q:
            for r in range(3):
                x=(a+r)%3
                if c in at: hyp.add((add(at[c],x,-1),r))
                if b in at:
                    for z in ((s,) if s else (1,-1)): hyp.add((add(at[b],(x-1)%3,-z),r))
        out=[]
        for p,r in hyp:
            e=ev(A,p); pl=[(A,p)]; seen={A}
            for t,b,c,a,s in q:
                x=(a+r)%3
                if c not in seen: k=add(p,x,1); e+=ev(c,k); pl.append((c,k)); seen.add(c)
                if b not in seen:
                    if s: k=add(p,(x-1)%3,s); e+=ev(b,k); pl.append((b,k)); seen.add(b)
                    else:
                        o2=[(ev(b,add(p,(x-1)%3,z)),z) for z in (1,-1)]; o2.sort(reverse=True); e+=o2[0][0]; seen.add(b)
                        if o2[0][0]-o2[1][0]>=15 and o2[0][0]>10: pl.append((b,add(p,(x-1)%3,o2[0][1])))
            out.append((e,p,r,pl))
        out.sort(key=lambda z:-z[0]); return out
    A,q=pieces[seed]; p0=(0,0,0); put(A,p0); done[seed]=(p0,0)
    for t,b,c,a,s in q:
        put(c,add(p0,a,1)); 
        if s: put(b,add(p0,(a-1)%3,s))
    grow=True
    dirty=set().union(*[by[g] for g in at])
    while dirty:
        best=[]
        for i in dirty:
            if i in done: continue
            r=look(i); 
            if not r: continue
            m=r[0][0]-(r[1][0] if len(r)>1 else 0)
            if m>=15 and r[0][0]>=35: best.append((min(m,60)+min(r[0][0],80)*.2,i,r[0]))
        if not best: break
        best.sort(key=lambda z:-z[0]); new=set(); used=0
        for v,i,(e,p,r,pl) in best[:max(1,len(best)//4)]:
            z=look(i); 
            if z[0][0]-(z[1][0] if len(z)>1 else 0)<15 or z[0][0]<35: continue
            e,p,r,pl=z[0]; done[i]=(p,r); used+=1
            for g,k in pl:
                if put(g,k):
                    new|=by[g]
                    for d in range(3):
                        for sg in (1,-1):
                            for h in cell.get(add(k,d,sg),()): new|=by[h]
        dirty=(dirty|new)-set(done)
        if not used: break
    return at,cell,done
def report(at,cell,done):
    ok=bad=0
    for i,(p,r) in done.items():
        A,q=pieces[i]; n=[(A,p)]
        for t,b,c,a,s in q:
            n.append((c,add(p,(a+r)%3,1)))
            if s: n.append((b,add(p,(a+r-1)%3,s)))
            elif b in at: k=(add(p,(a+r-1)%3,1),add(p,(a+r-1)%3,-1)); n.append((b,at[b] if at[b] in k else k[0]))
        for g,k in n: ok+=at.get(g)==k; bad+=(g in at) and at[g]!=k
    co=[M(a,b)/1.3 for v in cell.values() for i,a in enumerate(v) for b in v[:i]]
    print(f"groups placed {len(at)} of {ng}, cells {len(cell)}, fans placed {len(done)} of {len(pieces)}, triangles {sum(len(pieces[i][1]) for i in done)}; places agreeing {ok}, not {bad} ({ok/(ok+bad):.3f}); pairs of groups in one cell {len(co)}, score over 0 in {np.mean(np.array(co)>0) if co else 0:.3f}, median {np.median(co) if co else 0:.1f}",flush=True)
order=sorted(range(len(pieces)),key=lambda i:-len(pieces[i][1])); best=None
for s in order[:25]:
    r=run(s); print("seed",s,len(pieces[s][1]),"-> groups",len(r[0]),"fans",len(r[2]))
    if best is None or len(r[0])>len(best[0]): best=r
    if len(r[0])>2500: break
report(*best)
if len(sys.argv)<3: import pickle; pickle.dump((best,pieces),open(o+"/grid.pkl","wb"))
