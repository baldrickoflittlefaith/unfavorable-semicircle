import sys; o=sys.argv[1]
import numpy as np, itertools
from collections import Counter,defaultdict
P=14130; T=(np.arange(2,2+P)%P).reshape(-1,3)
for lb in ("lab8","lab10","lab12"):
    L=np.load(o+f"/{lb}.npy")[T]; F=defaultdict(list)
    for t in range(len(L)): F[L[t,0]].append((L[t,1],L[t,2],t))
    def canon(e):
        # canonical text of the small directed graph: signature by refinement
        v=set(x for a in e for x in a[:2]); s={x:"" for x in v}
        for _ in range(4): s={x:str(hash((s[x],tuple(sorted(s[b] for a,b,_ in e if a==x)),tuple(sorted(s[a] for a,b,_ in e if b==x))))) for x in v}
        od=sorted(v,key=lambda x:s[x]); nm={}; 
        for x in od: nm[x]=len(nm)
        return tuple(sorted(s.values()))
    ex={}
    for n in range(1,10):
        C=Counter()
        for g,e in F.items():
            if len(e)==n: k=canon(e); C[k]+=1; ex.setdefault(k,e)
        if not C: continue
        print(lb,"A used",n,"times:",sum(C.values()))
        for k,c in C.most_common(6):
            nm={}; e=ex[k]; print("    ",c," ".join(f"{nm.setdefault(a,len(nm))}>{nm.setdefault(b,len(nm))}" for a,b,_ in e))
