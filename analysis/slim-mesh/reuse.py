"""Test 5"""
import sys; sys.path.insert(0,"analysis/slim-mesh")
from common import *
from scipy.spatial import cKDTree
S=joined(); W=rounds(unwaved(S)); R=rounds(S); rng=np.random.default_rng(3); v=rng.normal(size=(10,3)); v*=rng.uniform(4,8,10)[:,None]/np.linalg.norm(v,axis=1)[:,None]
f=turn(W[5],W[0]); W6=f(W[5])
for nm,X in (("wave off",W),("raw",R)):
  for rad in (.6,1.01,2.01):
    print(nm,"radius",rad)
    T=[cKDTree(x) for x in X]
    for i in range(6): print("  round",i+1,[ "%.3f"%(T[i].count_neighbors(T[j],rad)/np.mean([T[i].count_neighbors(cKDTree(X[j]+(u if nm=="wave off" else u.round())),rad) for u in v])) if i!=j else "same" for j in range(6)])
# how many distinct positions inside a round
for k in range(6):
    t=cKDTree(W[k]); n=np.array([len(x) for x in t.query_ball_point(W[k],1.0)]); print("round",k+1,"share of points with 0,1,2,3,4,5+ others within 1 level",(np.bincount(np.minimum(n-1,5))/P).round(3), "distinct raw colours",len(np.unique(R[k],axis=0)))
