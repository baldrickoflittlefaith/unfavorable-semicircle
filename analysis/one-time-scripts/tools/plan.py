from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import re,os,collections,json
S='/tmp/work/'
R=PROJECT + '/sources/web-finds/reddit/'
known={re.search(r'comments/(\w+)',l).group(1) for l in open(R+'all_thread_addresses.txt') if 'comments/' in l}
have={f[:-3] for f in os.listdir(R+'threads')}
c=collections.defaultdict(list)
for l in open(S+'cdx_reddit.txt'):
    t,u,st,m,n=l.split()
    x=re.search(r'comments/(\w+)(?:/([^/?]*))?(?:/(\w*))?(.*)$',u)
    if x and 'html' in m: c[x.group(1).lower()].append((t,u,int(n),bool(x.group(3)),'?' in u))
def score(e):
    t,u,n,perm,q=e
    old='old.reddit' in u or t<'20180401'
    return (not perm, not q, old, n)
plan=[]
for i,v in c.items():
    if i in have: continue
    b=sorted(v,key=score,reverse=True)[:3]
    plan.append((i,[(e[0],e[1],e[2]) for e in b]))
plan.sort(key=lambda p:int(p[0],36))
# order: Feb-Mar 2016 first
hot=[p for p in plan if int('46a000',36)<=int(p[0],36)<=int('4a0000',36)]
plan=hot+[p for p in plan if p not in hot]
json.dump(plan,open(S+'plan.json','w'))
print(len(known),len(have),len(c),'known-not-have',len(known-have),'of which in wayback',len((known-have)&set(c)),'wayback not known',len(set(c)-known),'plan',len(plan),'hot',len(hot))
print('missing entirely',len(known-have-set(c)))
json.dump(sorted(known-have-set(c),key=lambda x:int(x,36)),open(S+'nowb.json','w'))
print(collections.Counter(p[1][0][0][:4] for p in plan))
