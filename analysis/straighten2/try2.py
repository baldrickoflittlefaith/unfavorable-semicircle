from cases import *; from place import *; import time
net=getnet(sys.argv[1]); P=int(sys.argv[2]); names=sys.argv[3].split(',')
def ms(p,t): a=np.array([score(q,t,100) for q in p]); return ' '.join('%.2f'%v for v in a[:,:4].mean(0))+' lost %d'%a[:,4].mean()
for nm,l,x,t in sets('design',(.1,.35)):
    if nm not in names: continue
    s=time.time(); T=np.sort(t)-t.min(); p,ev,r,w=sweep(net,x,100,P=P); print(nm,l,'true: %s; %.0f bits'%(ms([T],t),evidence_of(net,x,100,T[None])[0]),'| front:',ms(p[:1],t),'%.0f bits, all ways %.0f; %.0fs'%(evidence_of(net,x,100,p[:1])[0],ev,time.time()-s),flush=True)
    for lab,p0 in (('from front',p[::P//4]),('from truth',np.stack([T]*4))):
        s=time.time(); q=settle(net,x,100,p0,sweeps=6,log=lambda i,q,m:print('    ',lab,i,ms(q.cpu().numpy(),t),'%.0f bits, moved %.2f, %.0fs'%(evidence_of(net,x,100,q).mean(),m,time.time()-s),flush=True) if i%2 else None)
        q=q.cpu().numpy(); m,a=middle(q,100); print('  ',lab,'middle one',ms([m],t),'expects %.2f'%a)
