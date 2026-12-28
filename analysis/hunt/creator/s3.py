# pauses: characters either side of every gap; bursts; m4a files; season boundaries
import sys;sys.path.insert(0,'/tmp/work/hunt/creator')
from lib import *
for thr in (60,300,1800):
    print('== gap >',thr)
    for s,v in by.items():
        if s in(1,12,15,20,21,22,23,26): continue
        g=[i for i in range(1,len(v)) if v[i]['t']-v[i-1]['t']>thr]
        if not g: continue
        print(s,len(g),'before:',''.join(v[i-1]['c'] for i in g)[:300],'after:',''.join(v[i]['c'] for i in g)[:300])
        if thr==300: print('   ',[(i,f(v[i-1]['t'])[3:],v[i]['t']-v[i-1]['t'],v[i-1]['c'],v[i]['c']) for i in g][:20])
print('non-mp4',[(r['season'],r['order'],f(r['t']),r['c'],r['number'],r['path'][-4:]) for r in R if not r['path'].endswith('mp4')])
print('gap to next season (h) & rate:')
ss=list(by)
for a,b in zip(ss,ss[1:]): print(a,'->',b,round((by[b][0]['t']-by[a][-1]['t'])/3600,1),end='; ')
