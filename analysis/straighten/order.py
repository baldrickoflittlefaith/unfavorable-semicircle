"""Which clock gives the best order? Evidence of the forecast from the two videos before only, no rows. Fewer bits = better."""
import sys;sys.path.insert(0,'analysis/straighten')
from st import *
print('bits needed for each season without rows, by order; the general colours cost the same in each'); print('season videos    file   listed  earlier | chosen')
for s in ('1','3','4','5','6','7a','7b','9','10','11','13','14','15','16','17'):
    e=[]
    for k in ('file','listed','earlier'): x,_,_=season(s,k); e.append(-fit(x,50,density(x),rows=0,iters=20).e)
    print(f'{s:>5} {len(x):6} '+' '.join(f'{v:8.0f}' for v in e),'|',('file','listed','earlier')[int(np.argmin(e))],flush=True)
