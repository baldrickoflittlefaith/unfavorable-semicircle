"""Practice sums for the second version; NAME@14 is a sound slowed 14 times.   PY -B practice2.py WORK cullet+yti yvO@14+redloc@10\nThe runs named in CHECKS.txt had steps=1200, rounds=4 and bend=.03 or .2 in model2.py."""
import sys, time
import plant, model2
from model2 import *
W=sys.argv[1]
def sl(n,v,secs=100):
    z=np.load(f"{W}/src/{n}.npy"); return np.clip(1.5*np.interp(np.arange(0,min(len(z)-1,S*secs*v),v),np.arange(len(z)),z),-1,1).astype("f8")
_l=plant.load
def load(W,n): return sl(*[(p[0],1/float(p[1])) for p in [n.split("@")]][0]) if "@" in n else _l(W,n)
plant.load=load
for pr in sys.argv[2:]:
    A,B=pr.split("+");t=time.time();al,x,ta,tb,d=plant.planted(W,A,B);rng=np.random.default_rng(3);torch.manual_seed(3);L=wide2(W,rng,A.split("@")[0],B.split("@")[0]);print(pr,"lib",len(L),"baseline %.3f n %d"%score(choices(x,np.ones(len(ta)),ta,tb))[1:],flush=True)
    solve(W,al,x,L,rng,f"v-{A}-{B}",tell=lambda y:print(pr,"RIGHT %.3f of %.3f n %d"%score(choices(x,y,ta,tb)),"%.0f s"%(time.time()-t),flush=True))
