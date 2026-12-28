"""the two rules of the consensus, and the single layout of most agreement, on design pictures"""
from cases import *; from method import *
def stack(p,W): p=np.asarray(p)-np.min(p); e=np.ones(p.max()+1,bool); e[p]=0; return e[:-W][e[W:]].mean()
net=getnet(sys.argv[1]); T_=[]; os.makedirs(T2+'/des',exist_ok=True)
for nm,l,x,t in sets('design',(.1,.2,.35)):
    if l==.2 or nm not in ('sphere','brill','page','bering','d00','d01','d03','d05','d07','d09'): continue
    f=f'{T2}/des/{nm}-{l}.npz'
    if not os.path.exists(f): np.savez(f,s=everything(net,x,100)[2]['samples'])
    S=np.load(f)['s']; o=[]; A=None
    for r in (1,2): p,A=consensus(S,100,rule=r); u=score(p,t,100); o+=[u[1],u[3],stack(p,100),np.nanmean(certainty(p,A,100))]
    m=max(S,key=lambda q:np.nansum(certainty(q-q[0],A,100))); u=score(m,t,100); o+=[u[1],u[3],stack(m,100),stack(np.sort(t),100)]; T_.append([l]+o)
    print(nm,l,'first rule: pairs %.2f recall %.2f stacked %.2f expects %.2f | second: %.2f %.2f %.2f %.2f | medoid %.2f %.2f %.2f | stacked in truth %.2f'%tuple(o),flush=True)
T_=np.array(T_)
for l in (.1,.35): print(l,T_[T_[:,0]==l][:,1:].mean(0).round(3))
