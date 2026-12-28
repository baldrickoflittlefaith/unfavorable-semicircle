import sys; sys.path.insert(0,"analysis/slim-mesh")
from common import *
p=np.load(sys.argv[1]+"/pairs.npy"); W=rounds(unwaved(joined()))
a,b,s=p[:,0].astype(int),p[:,1].astype(int),p[:,2]; lag=b-a
d=np.linalg.norm(W[:,a]-W[:,b],axis=2)
print("pairs with score>11, by lag: share of rounds with distance <1,<2,<3,<5, 8-20")
for lo,hi in ((1,2),(2,3),(3,4),(4,7),(7,13),(13,30),(30,60),(60,120),(120,400),(400,2000),(2000,14130)):
    k=(lag>=lo)&(lag<hi)&(s>11); x=d[:,k]; print(lo,hi,k.sum(),[(x<t).mean().round(3) for t in (1,2,3,5)],((x>8)&(x<20)).mean().round(3))
