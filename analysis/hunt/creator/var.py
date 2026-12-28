import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; from itertools import groupby
for s in(9,10):
    v=by[s]; m=C.Counter(r['audio_md5'] for r in v); big={h for h,c in m.most_common(2)}
    seq=''.join('A' if r['audio_md5'] in big else 'b' for r in v)
    g=[(k,len(list(q))) for k,q in groupby(seq)]; print(s,len(g),g[:60])
    i=0
    for k,n in g[:8]: print(k,n,v[i]['order'],f(v[i]['t']),f(v[i+n-1]['t']),v[i]['rgb'] if 'rgb' in v[i] else (v[i]['r'],v[i]['g'],v[i]['b'])); i+=n
for s in(2,4,20,26): 
    m=C.Counter(r['audio_md5'] for r in by[s]); 
    if s==4: print([ (r['order'],f(r['t']),r['number'],r['char'],m[r['audio_md5']]) for r in by[4] if m[r['audio_md5']]<100])
sets={}
for s,v in by.items(): sets[s]={r['audio_md5'] for r in v}
print('shared audio between seasons',[(a,b,len(sets[a]&sets[b])) for a in sets for b in sets if a<b and sets[a]&sets[b]])
