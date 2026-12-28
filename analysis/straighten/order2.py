"""Second question, asked after order.txt: is 'earlier of the two' better still when the listed time is first set back by c seconds? No rows are used."""
import sys;sys.path.insert(0,'analysis/straighten')
from st import *
Cs=(-10,-5,-2,0,2,3,4,5,6,8,12,20); print('bits needed without rows, above the best; listed time set back by c seconds, then the earlier of the two'); print('season '+' '.join(f'{c:6}' for c in Cs))
for s in ('4','5','6','7b','10','9','13','16','17'):
    x,t,_=season(s); e=[]
    for c in Cs: k=np.minimum(t[:,0],t[:,1]-c); o=np.lexsort((t[:,0],k)); e.append(-fit(x[o],50,density(x),rows=0,iters=8).e)
    print(f'{s:>6} '+' '.join(f'{v-min(e):6.0f}' for v in e),flush=True)
