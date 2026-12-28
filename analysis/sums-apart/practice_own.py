"""Practice sums for the first version, own answers used as lessons.   PY -B practice_own.py WORK w y9tj+cullet redloc+yZi   (after practice.py)"""
import sys, time
from plant import *
W=sys.argv[1]; tag=sys.argv[2]
for pr in sys.argv[3:]:
    A,B=pr.split("+");t=time.time();al,x,ta,tb,d=planted(W,A,B);rng=np.random.default_rng(2);L=wide(W,rng,A,B);net=Net();net.load_state_dict(torch.load(f"{W}/{tag}-{pr}.pt"));net.eval()
    y=say(net,x);print(pr,"before %.3f baseline %.3f n %d"%score(choices(x,y,ta,tb)),flush=True)
    for r in range(2):
        A1,B1=apart(x,y);T=tapes(W,al,L,rng,f"a-{A}-{B}",12,B1,.7)+tapes(W,A1,L,rng,f"a-{A}-{B}",12,B1,.7);train(net,T,400,rng,lr=1e-3);y=say(net,x);print(pr,"round",r+1,"RIGHT %.3f baseline %.3f n %d"%score(choices(x,y,ta,tb)),"%.0f s"%(time.time()-t),flush=True)
