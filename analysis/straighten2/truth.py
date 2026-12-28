"""The diagnosis again, for the new model: chains begun at the truth, consensus of them, against the whole method. And: fronts held to a higher loss rate."""
from cases import *; from method import *
net=getnet(sys.argv[1]); g=lambda v,t:score(v,t,100)[1]; T_=[]
for nm,l,x,t in sets('design',(.1,.35)):
    if nm not in ('brill','page','d00','d02','d05','d07','d08','d09'): continue
    T=np.sort(t)-t.min(); keep=[]; q=settle(net,x,100,np.stack([T]*6),sweeps=10,seed=5,log=lambda i,q,m:keep.append(q.cpu().numpy().copy())); c,_=consensus(np.concatenate(keep[4:]),100); e0=evidence_of(net,x,100,T[None])[0]; e1=evidence_of(net,x,100,q).mean()
    R_=[]
    for r in (.1,.35): p,ev,rt,w=sweep(net,x,100,P=48,rate0=r,step=.1); R_.append('rate %.2f held: %.0f bits, pairs %.2f, lost %d'%(r,ev,g(p[0],t),p[0][-1]+1-len(x)))
    T_.append((l,np.mean([g(v,t) for v in keep[-1]]),g(c,t))); print(nm,l,'from truth: chains %.2f, consensus %.2f, lost %d of %d; bits of the true layout %.0f, of the chains %.0f |'%(T_[-1][1],T_[-1][2],c[-1]+1-len(x),T[-1]+1-len(x),e0,e1),' | '.join(R_),flush=True)
T_=np.array(T_)
for l in (.1,.35): print(l,T_[T_[:,0]==l][:,1:].mean(0).round(3))
