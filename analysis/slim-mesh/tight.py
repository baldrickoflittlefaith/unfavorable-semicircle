"""Test 7"""
import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
X=rounds(unwaved(np.load(o+"/yuv.npy"))); p=np.load(o+"/pairs.npy"); p=p[p[:,2]>11]; from collections import defaultdict
N=defaultdict(dict)
for a,b,s in p: N[int(a)][int(b)]=s; N[int(b)][int(a)]=s
rng=np.random.default_rng(0); G=[]
for a in range(P):
    nb=[b for b in N[a]]
    if len(nb)<3: continue
    for _ in range(3):
        b,c,d=rng.permutation(nb)[:3]
        if c in N[b] and d in N[b] and d in N[c]: G.append((a,b,c,d))
G=np.array(sorted(set(tuple(sorted(g)) for g in G))); G=np.array([rng.permutation(g) for g in G]); print(len(G),"groups of four")
L=lambda a,b:np.log1p(np.linalg.norm(X[:,a]-X[:,b],axis=2)); z=lambda x:x-x.mean(0)
near=lambda g:(np.ptp(np.sort(g,1),axis=1)); u=z(L(G[:,0],G[:,1])); v=z(L(G[:,2],G[:,3])); print("same group:",np.corrcoef(u.ravel(),v.ravel())[0,1].round(3),"| other group:",np.corrcoef(u.ravel(),np.roll(v,7,1).ravel())[0,1].round(3))
k=np.array([min(abs(g[0]-g[2]),abs(g[0]-g[3]),abs(g[1]-g[2]),abs(g[1]-g[3]))>200 for g in G]); print("groups whose two pairs are over 200 places apart:",k.sum(),np.corrcoef(u[:,k].ravel(),v[:,k].ravel())[0,1].round(3))
