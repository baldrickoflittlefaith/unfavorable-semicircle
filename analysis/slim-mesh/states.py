"""Test 4"""
import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
from collections import Counter,defaultdict
from scipy.cluster.hierarchy import linkage,fcluster
X=rounds(unwaved(np.load(o+"/rgb.npy"))); lab=np.load(o+"/lab.npy"); S=np.load(o+"/S.npy"); g=defaultdict(list)
for x,l in enumerate(lab): g[l].append(x)
for n in (3,4,5,6,9):
    C=Counter(); per=[]
    for v in g.values():
        if len(v)!=n: continue
        v=np.array(v); parts=[]
        for k in range(6):
            f=fcluster(linkage(X[k,v],"average"),7,"distance"); C[tuple(sorted(Counter(f).values(),reverse=True))]+=1; parts.append(f)
        per.append(parts)
    print(n,"groups",len(per),{str(a):round(b/len(per)/6,3) for a,b in C.most_common(9)})
    # does the partition persist? pairs together in round i: chance to be together in round j, inside the same group
    per=np.array(per); T=per[:,:,:,None]==per[:,:,None,:]; iu=np.triu_indices(n,1); T=T[:,:,iu[0],iu[1]].astype(float); m=T.mean(2,keepdims=True); Z=T-m; c=[ (Z[:,i]*Z[:,j]).sum()/np.sqrt((Z[:,i]**2).sum()*(Z[:,j]**2).sum()) for i in range(6) for j in range(i)]; print("   persistence of who is with whom, correlation between rounds:",np.round(c,2).tolist()); print("   share of pairs together, by round",T.mean((0,2)).round(2).tolist())
