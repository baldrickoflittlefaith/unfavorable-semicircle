import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from net import net
S=np.load(o+"/S.npy"); I,J=np.where(np.triu(S>6,1)); V=S[I,J]
for T in (8,10,12,14):
    m=V>T; n,l=connected_components(coo_matrix((np.ones(m.sum()),(I[m],J[m])),(P,P)),False); s=np.bincount(l); ins=out=0; 
    for g in np.where(s>=3)[0]:
        v=np.where(l==g)[0]; q=S[np.ix_(v,v)][np.triu_indices(len(v),1)]; ins+=(q>0).sum(); out+=(q<=0).sum()
    print(f"T {T}: groups {n}, inside pairs over 0: {ins/(ins+out):.3f}, uses per corner (1,2,3...):",np.bincount(s)[1:].tolist()); 
    for ph in (0,1,2): net(l,ph)
    np.save(o+f"/lab{T}.npy",l)
