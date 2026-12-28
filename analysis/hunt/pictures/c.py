import sys;sys.path.insert(0,'/tmp/work/hunt/pictures')
from lib import *
# same-title pairs: expected same-char under each season's char frequencies
import collections
U=np.where(se<99)[0];d=collections.defaultdict(list)
for i in U:d[num[i]].append(i)
P=[(a,b) for v in d.values() for k,a in enumerate(v) for b in v[k+1:] if ci[a]>=0 and ci[b]>=0]
fr={}
def F(i):
    s=(se[i],(i-np.where(se==7)[0][0])<270 if se[i]==7 else 0)
    if s not in fr:
        m=se==se[i]
        if se[i]==7:
            m&=(np.arange(len(se))-np.where(se==7)[0][0]<270)==s[1]
        fr[s]=np.bincount(ci[m&(ci>=0)],minlength=36)/((m&(ci>=0)).sum())
    return fr[s]
e=[(F(a)*F(b)).sum() for a,b in P];o=sum(ci[a]==ci[b] for a,b in P);print('same-title same char',o,'exp %.1f sd %.1f'%(sum(e),sum(x*(1-x) for x in e)**.5),len(P))
# S9 100x100 check
m=np.where((se==9))[0];print('S9 lum hist',np.histogram(T['y'][m],10))
