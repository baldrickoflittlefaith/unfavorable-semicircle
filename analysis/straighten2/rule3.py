"""third rule, from the layouts saved by rule.py"""
from cases import *; from consensus import *; import time
def stack(p,W): p=np.asarray(p)-np.min(p); e=np.ones(p.max()+1,bool); e[p]=0; return e[:-W][e[W:]].mean()
T_=[]
for nm,l,x,t in sets('design',(.1,.2,.35)):
    f=f'{T2}/des/{nm}-{l}.npz'
    if not os.path.exists(f): continue
    S=np.load(f)['s']; s=time.time(); o=[]
    for r in (1,2,3): p,A=consensus(S,100,rule=r); u=score(p,t,100); o+=[u[1],u[3],stack(p,100),np.nanmean(certainty(p,A,100))]
    m=max(S,key=lambda q:np.nansum(certainty(q-q[0],A,100))); u=score(m,t,100); o+=[u[1],u[3],stack(m,100),stack(np.sort(t),100)]; T_.append([l]+o); print(nm,l,' | '.join('%.2f %.2f %.2f %.2f'%tuple(o[i:i+4]) for i in (0,4,8,12)),'%.0fs'%(time.time()-s),flush=True)
print('columns, each: pairs within 1, recall, empty under empty, expected right; first, second, third rule; last block: medoid pairs, recall, empty under empty, and empty under empty in the true layout'); T_=np.array(T_)
for l in (.1,.35):
    if (T_[:,0]==l).any(): print(l,T_[T_[:,0]==l][:,1:].mean(0).round(3))
