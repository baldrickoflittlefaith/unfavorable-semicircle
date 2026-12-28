"""many short searches, then chains, then consensus"""
from cases import *; from place import *; from consensus import *; import time
net=getnet(sys.argv[1]); names=sys.argv[2].split(','); L=[float(v) for v in sys.argv[3].split(',')]; f=lambda u:'%.2f/%.2f/%.2f (%.2f) lost %d of %d'%tuple(u)
for nm,l,x,t in sets('design',(.1,.2,.35)):
    if nm not in names or l not in L: continue
    s=time.time(); S=[];ev=[]
    for k in range(6): p,e,r,w=sweep(net,x,100,P=48,seed=k); S.append(p[0]); ev.append(e)
    b=np.argsort(ev)[::-1]; print(nm,l,'fronts:',' '.join('%.0f:%.2f'%(ev[i],score(S[i],t,100)[1]) for i in b),'%.0fs'%(time.time()-s),flush=True)
    S=np.stack([S[i] for i in b]); c,A=consensus(S,100); print('   consensus of fronts',f(score(c,t,100)),flush=True)
    keep=[]; q=settle(net,x,100,S[[0,0,1,1,2,2]],sweeps=6,log=lambda i,q,m:keep.append(q.cpu().numpy().copy())); K=np.concatenate(keep[2:]); print('   chains',' '.join('%.2f'%score(v,t,100)[1] for v in keep[-1]),'%.0fs'%(time.time()-s),flush=True)
    for nme,Z in (('all chains',K),('+fronts',np.concatenate([K,S])),('best two',K[np.arange(len(K))%6<2])):
        c,A=consensus(Z,100); r=certainty(c,A,100); print('   consensus',nme,f(score(c,t,100)),'expects %.2f'%np.nanmean(r),flush=True)
