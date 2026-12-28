import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
from collections import Counter,defaultdict
l=np.load(o+"/lab10.npy"); T=(np.arange(2,2+P)%P).reshape(-1,3); L=l[T]; nt=len(L)
par=list(range(nt))
def find(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
H=defaultdict(list)
for t in range(nt):
    for i in range(3): H[(L[t,i],L[t,(i+1)%3])].append((t,i))
part=np.zeros((nt,3),int)
for (u,v),x in H.items():
    for t,i in x:
        part[t,i]=len(H.get((v,u),[]))
        for s,_ in H.get((v,u),[]): par[find(t)]=find(s)
print("triangles by number of edges with a partner",np.bincount((part>0).sum(1)).tolist()); print("which edge has a partner (AB, BC, CA)",(part>0).mean(0).round(3).tolist())
c=np.array([find(t) for t in range(nt)]); u,n=np.unique(c,return_counts=True); print("pieces joined by edges: sizes",sorted(Counter(n.tolist()).items())); 
q=defaultdict(list)
for t in range(nt): q[c[t]].append(t)
for size in (3,4,6):
    C=Counter()
    for v in q.values():
        if len(v)!=size: continue
        ids=Counter(L[v].ravel().tolist()); C[(len(ids),tuple(sorted(ids.values(),reverse=True)))]+=1
    print("pieces of",size,"triangles: (corners, uses) ",C.most_common(6))
# pieces by corners only
par=list(range(nt)); w=defaultdict(list)
for t in range(nt):
    for g in L[t]: w[g].append(t)
for v in w.values():
    for s in v[1:]: par[find(s)]=find(v[0])
c2=np.array([find(t) for t in range(nt)]); u,n=np.unique(c2,return_counts=True); print("pieces joined by corners: sizes",sorted(n.tolist())[::-1][:20],len(n))
z=[v for v in q.values() if len(v) in (5,6,7,8)][:3]
for v in z: print("piece",[(t,L[t].tolist()) for t in v])
# list position of partners
d=[abs(s-t) for (a,b),x in H.items() if a<b for t,_ in x for s,_ in H.get((b,a),[])]; print("distance in the list between partners, triangles:",Counter(d).most_common(20)); print("quantiles",np.quantile(d,[.25,.5,.75,.9]))
use=np.array([[len(w[g]) for g in L[t]] for t in range(nt)]); print("mean uses of corner A, B, C",use.mean(0).round(2)); print("consecutive triangles sharing: ",{k:float(np.mean([len(set(L[t])&set(L[t+k])) >0 for t in range(nt-k)]).__round__(3)) for k in (1,2,3,4,5,10,50)})
