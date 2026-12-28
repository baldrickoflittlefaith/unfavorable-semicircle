import sys; o=sys.argv[1]
import numpy as np
from collections import Counter,defaultdict
lab=np.load(o+"/lab.npy"); S=np.load(o+"/S.npy"); g=defaultdict(list)
for x,l in enumerate(lab): g[l].append(x)
T=lambda x:"CAB"[(x+0)%3] if 0 else "BCA"[x%3]
for n in (2,3,4,6): 
    q=[v for v in g.values() if len(v)==n]; print(n,len(q),"types",Counter("".join(sorted(T(x) for x in v)) for v in q).most_common(8)); print("   lags",Counter(tuple(np.diff(v).tolist()) for v in q).most_common(12))
q=[v for v in g.values() if len(v)==3]; st=[np.mean([S[a,b] for a in v for b in v if a<b]) for v in q]; o_=np.argsort(st)[::-1]
print("strongest size-3 groups:"); 
for k in o_[:25]: print("  ",q[k],"".join(T(x) for x in q[k]),"tri",[ (x+1)//3 for x in q[k]],round(float(st[k]),1))
# for the triangles, groups of the 3 corners
print("first 40 triangles from place 2, group ids"); u={}; 
for t in range(40): 
    v=[2+3*t+i for i in range(3)]; print("  ",t,[u.setdefault(lab[x],len(u)) for x in v],[len(g[lab[x]]) for x in v])
