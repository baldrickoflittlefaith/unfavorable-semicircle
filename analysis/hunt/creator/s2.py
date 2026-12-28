import sys;sys.path.insert(0,'/tmp/work/hunt/creator')
from lib import *
for s in (2,3,8,11,13,14): print(s,''.join(r['c'] for r in by[s]))
for s in (18,19,20,24,25,26):
    for r in by[s]:
        if s!=20 or r['c']!='_' or 'odd music'!=r['char']: print(s,r['order'],f(r['t']),r['number'],r['char'],r['r'],r['g'],r['b'],r['youtube_id'])
print('15:',[(i,r['c']) for i,r in enumerate(by[15]) if r['c']!='_'], C.Counter(r['char'] for r in by[15]))
print('start/end 60 of all'); 
for s,v in by.items(): print(s,''.join(r['c'] for r in v[:70]),'...',''.join(r['c'] for r in v[-70:]))
