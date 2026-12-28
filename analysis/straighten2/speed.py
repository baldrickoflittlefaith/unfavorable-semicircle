from cases import *; from place import *; from consensus import *; import time
net=getnet(sys.argv[1])
for nm,l,x,t in sets('design',(.35,)):
    if nm!='d03': continue
    for k in range(3): s=time.time(); p,e,r,w=sweep(net,x,100,P=48,seed=k); print('sweep %.1fs'%(time.time()-s),e,score(p[0],t,100),flush=True)
    for k in range(3): s=time.time(); q=settle(net,x,100,p[:4],sweeps=1,seed=k); print('settle %.1fs'%(time.time()-s),score(q[0].cpu().numpy(),t,100),evidence_of(net,x,100,q),flush=True)
    s=time.time(); c,A=consensus(np.concatenate([p,q.cpu().numpy()]),100); print('consensus %.1fs'%(time.time()-s),score(c,t,100),np.nanmean(certainty(c,A,100)))
