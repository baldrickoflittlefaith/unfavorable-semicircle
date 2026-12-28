import sys;sys.path.insert(0,'/tmp/work/hunt/creator')
from lib import *; import numpy as np,wave
st=[(s,D.datetime.fromtimestamp(v[0]['t'],D.UTC).strftime('%H:%M')) for s,v in by.items()]; print('starts UTC',st)
for s in(3,4,5,7,8,11,13,14,16):
    v=by[s]; g=np.array([b['t']-a['t'] for a,b in zip(v,v[1:])]); c=np.array([r['c'] for r in v[1:]]); m=c=='*'
    big=g>300; print(s,'median gap before A..9',np.median(g[m]),'before single',np.median(g[~m]),'| gaps>300s:',big.sum(),'of which before A..9',(big&m).sum(),'share of A..9',round(m.mean(),3))
    if s in(4,5,7,16):
        o=(~m)&(g<60); meds={x:g[o&(c==x)].mean() for x in AL}; w=np.array(list(meds.values())); n=np.array([(o&(c==x)).sum() for x in AL]); mu=g[o].mean(); chi=((w-mu)**2*n/g[o].var()).sum(); print('   gap differs by letter? chi2',round(chi),'dof 35')
        if s==16: h=g[m]; print('   gaps before A..9 in s16 by time',[ (f(v[i*750]['t'])[9:14],int(np.median(g[i*750:(i+1)*750][m[i*750:(i+1)*750]]))) for i in range(10)])
