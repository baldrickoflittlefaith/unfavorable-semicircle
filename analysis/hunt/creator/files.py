import sys,re;sys.path.insert(0,'/tmp/work/hunt/creator')
from lib import *
S_=S+'creator/'; D={}
for i in range(3):
    for l in open(S_+f'pr{i}.txt',errors='replace'):
        p=l.rstrip('\n').split('|',3)
        if len(p)>3: D[p[0]]=p
print('probed',len(D)); G=C.defaultdict(lambda:C.Counter()); odd=[]
for s,v in by.items():
    K=C.Counter()
    for r in v:
        p=D.get(r['youtube_id'])
        if not p: continue
        x=p[3]; g=lambda k:re.findall(k+r'=([^| ]*)',x); r['key']=(g('profile')[0] if g('profile') else '',(g('width') or ['-'])[0],(g('r_frame_rate') or ['-'])[0],(g('channels') or ['-'])[0],(g('nb_streams') or ['-'])[0],(g('tag:encoder') or ['-'])[0]); r['fr']=(g('nb_frames') or ['-'])[0]; r['size']=int(p[1]); K[r['key']]+=1; r['mt']=int(p[2])
    top=K.most_common(1)[0][0] if K else None
    fr=C.Counter((r['c'] if r['c'] in '*_' else 'L',r.get('fr')) for r in v if 'fr' in r)
    print(s,sum(K.values()),K.most_common(3),fr.most_common(5))
    for r in v:
        if 'key' in r and r['key']!=top: odd.append((s,r['order'],f(r['t']),r['number'],r['c'],r['key'],r['fr'],r['size']))
print('ODD',len(odd)); [print(o) for o in odd[:60]]
Lf=C.defaultdict(C.Counter)
for r in R:
    if 'fr' in r and r['c'] in AL: Lf[int(r['season'])][r['fr']]+=1
for s,c in Lf.items():
    m=c.most_common(1)[0][0]; o=[(r['order'],r['c'],r['fr']) for r in by[s] if r.get('fr')!=m and r['c'] in AL and 'fr' in r]
    print(s,'main frames',m,'odd',len(o),''.join(a[1] for a in o)[:200],o[:6])
