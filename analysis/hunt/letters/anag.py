import sys;sys.path.insert(0,sys.argv[1])
from common import *;from words import *
from math import factorial
uc[17500:17770]=-1
def dens(n):return n
rs=np.random.default_rng(0).integers(1,2**62,37,dtype=np.uint64)  # additive multiset hash
tot=0
for L in range(7,13):
  W=[w for w in base if len(w)==L];
  h={int(sum(int(rs[AL.index(c)]) for c in w)%2**64):w for w in W};arr=np.array(sorted(h),dtype=np.uint64)
  e=0;H=[]
  ways={}
  for w in W:
    p=factorial(L)
    for c in collections.Counter(w).values():p//=factorial(c)
    e+=p/36**L
  nw=0
  for s in [2,3,4,5,7,8,11,13,14,16]:
    i=np.where(us==s)[0];x=uc[i];v=np.where((x>=0)&(x<36),rs[np.clip(x,0,36)],0).astype(np.uint64);g=np.r_[0,np.cumsum((x<0)|(x==36))]
    c=np.r_[np.uint64(0),np.cumsum(v,dtype=np.uint64)];z=c[L:]-c[:-L];ok=g[L:]==g[:-L];nw+=ok.sum()
    for p in np.where(ok&np.isin(z,arr))[0]:H.append((s,int(p),''.join(AL[a] for a in x[p:p+L]),h[int(z[p])]))
  print(L,'hits',len(H),'expected',round(e*nw,2),[x for x in H if x[3] in CUST or L>=9])
