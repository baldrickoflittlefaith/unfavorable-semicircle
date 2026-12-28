import sys; sys.path.insert(0,"analysis/slim-mesh")
from common import *
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
p=np.load(sys.argv[1]+"/pairs.npy"); S=joined(); W=rounds(unwaved(S)); R=rounds(S)
q=p[p[:,2]>10]; lag=(q[:,1]-q[:,0]).astype(int); print("lag hist (score>10)",np.histogram(lag,[1,2,3,4,5,6,7,10,20,40,100,300,1000,3000,14130])[0]); print("commonest lags",sorted(zip(*np.unique(lag,return_counts=True)),key=lambda z:-z[1])[:15])
print("phase pairs (a%3,b%3)",np.histogram2d(q[:,0]%3,q[:,1]%3,3)[0].astype(int).tolist())
for T in (10,12,14):
    q=p[p[:,2]>T].astype(int); n,l=connected_components(coo_matrix((np.ones(len(q)),(q[:,0],q[:,1])),(P,P)),False); s=np.bincount(l); print("T",T,"components",n,"sizes",np.bincount(np.minimum(s,30)))
c=np.bincount(l); big=[k for k in np.argsort(-c) if c[k]<=9][:5]
for k in big:
    m=np.where(l==k)[0]; print("cluster",m.tolist())
    for r in range(6): print("   round",r+1,[tuple(x) for x in W[r,m].round(0).astype(int).tolist()])
