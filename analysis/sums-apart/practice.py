"""Practice sums for the first version, first answer only.   PY -B practice.py WORK 1200 w y9tj+cullet redloc+yZi cullet+yti"""
import sys, time
from plant import *
W=sys.argv[1]; steps=int(sys.argv[2]); tag=sys.argv[3]
for pr in sys.argv[4:]:
    A,B=pr.split("+");t=time.time();al,x,ta,tb,d=planted(W,A,B);rng=np.random.default_rng(1);L=wide(W,rng,A,B);T=tapes(W,al,L,rng,f"t-{A}-{B}")
    torch.manual_seed(1);net=Net();print(pr,"lib",len(L),"zero %.2f"%(np.abs(x)<.15).mean(),"%.0f s"%(time.time()-t),flush=True)
    b0=score(choices(x,np.ones(len(ta)),ta,tb))
    for part in range(2):
        train(net,T,steps//2,rng,log=steps//2,lr=2e-3 if part==0 else 1e-3);y=say(net,x);R=choices(x,y,ta,tb);print(pr,"RIGHT %.3f baseline %.3f n %d"%score(R),"%.0f s"%(time.time()-t),flush=True)
    torch.save(net.state_dict(),f"{W}/{tag}-{pr}.pt")
