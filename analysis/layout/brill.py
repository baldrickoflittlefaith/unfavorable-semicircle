"""python3 -I brill.py tab.npz : score gap finding on BRILL (116 true gaps)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layout import *
T=load(sys.argv[1]); b=np.flatnonzero(T['season']==99); b=b[np.argsort(T['num'][b])]; num=T['num'][b]; rgb=T['rgb'][b].astype(float)
true=num-np.arange(len(num)); tj,tk=gaps(true); print('n',len(num),'gap places',len(tj),'lost',tk.sum()+true[0],'first',true[0],'max run',tk.max(),'in first row',(num[tj]<1000).sum())
s2=noise(rgb,997); print('s2',s2)
def score(g,name):
    j,k=gaps(g); o=[]
    for tol in (2,5,10,25,50):
        a=np.repeat(tj,tk);e=np.repeat(j,k);u=0;v=0;m=0
        while u<len(a) and v<len(e):
            if abs(a[u]-e[v])<=tol:m+=1;u+=1;v+=1
            elif a[u]<e[v]:u+=1
            else:v+=1
        o.append(f'{tol}: R{m/len(a):.2f} P{m/max(1,len(e)):.2f}')
    d=g+true[0]-true; d=d-int(np.median(d)); print(name,'lost',int(g[-1]),'|',' '.join(o),'| exact position %.2f within1 %.2f'%((d==0).mean(),(abs(d)<=1).mean()),flush=True)
for m in (.05,.2,.5,1.):
  for K,q in ((3,.004),(6,.004)):
    g,g0,c=align(rgb,1000,170,q=q,K=K,KM=4,s2=s2*m); score(g0,f'm{m} K{K} q{q} forward'); score(g,f'   refined {len(c)}')
