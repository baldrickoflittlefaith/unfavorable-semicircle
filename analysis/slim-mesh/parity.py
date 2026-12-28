import sys; o=sys.argv[1]
import numpy as np
from collections import deque,Counter,defaultdict
P=14130; T=(np.arange(2,2+P)%P).reshape(-1,3)
def test(L,pairs,name):
    E=set()
    for t in L:
        for i,j in pairs:
            if t[i]!=t[j]: E.add((min(t[i],t[j]),max(t[i],t[j])))
    G=defaultdict(list); [ (G[a].append(b),G[b].append(a)) for a,b in E]; col={}; par={}; comp=[]; tree=0; bad=0; depth=Counter()
    for s in sorted(G,key=lambda g:-len(G[g])):
        if s in col: continue
        col[s]=0; q=deque([s]); n=0; dist={s:0}
        while q:
            x=q.popleft(); n+=1
            for y in G[x]:
                if y not in col: col[y]=1-col[x]; par[y]=x; q.append(y); tree+=1
        comp.append(n)
    wrong=sum(col[a]==col[b] for a,b in E)
    # local refinement: majority vote sweeps, to undo single false links
    for _ in range(30):
        ch=0
        for x in G:
            w=sum(col[x]==col[y] for y in G[x])
            if 2*w>len(G[x]): col[x]^=1; ch+=1
        if not ch: break
    w2=sum(col[a]==col[b] for a,b in E); close=len(E)-tree; print(f"{name}: corners {len(G)}, links {len(E)}, closing links {close}, largest piece {max(comp)}, wrong after the first pass {wrong} ({wrong/close:.1%} of the closing ones), after votes {w2} ({w2/close:.1%})")
rng=np.random.default_rng(0)
for lb in ("lab10","lab12","lab14"):
    L=np.load(o+f"/{lb}.npy")[T]; print(lb); test(L,((0,1),(0,2)),"  A-B, A-C"); test(L,((0,1),(1,2)),"  A-B, B-C"); test(L,((0,2),(1,2)),"  A-C, B-C"); M=L.copy(); M[:,2]=rng.permutation(M[:,2]); test(M,((0,1),(0,2)),"  C shuffled")
