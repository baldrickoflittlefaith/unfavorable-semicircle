import re,csv,collections,math,numpy as np
pos={}
for l in open('lt2.log'):
    m=re.search(r"^(.*?)\s*([0-9a-f]{8}) n .*DELOCK \[\((.*?)\), \((.*?)\)\]",l)
    c=[tuple(map(float,m[3].split(','))),tuple(map(float,m[4].split(',')))]
    b=[q for q in c if q[0]==1.0]
    pos[m[2]]=(b[0][2],b[0][1])
k={h:round((p-4.8)/5) for h,(p,r) in pos.items()}
print(sorted((v,h,pos[h]) for h,v in k.items()))
r=[x for x in csv.DictReader(open('../videos.csv')) if x['season']=='20' and x['series']=='unnamed']
q=[(k.get(x['audio_md5'][:8]),x['number'],x['char'],x['time_utc_epoch']) for x in r]
s=[a[0] for a in q];print(len(s),s);print([ (a[1],a[2][:9]) for a in q if a[0] is None][:10])
s=[a for a in s if a is not None];c=collections.Counter(s);N=len(s);K=len(c)
ic=sum(v*(v-1) for v in c.values())/N/(N-1);print('N',N,'K',K,'IC',ic,'1/K',1/K,sorted(c.items()))
E0=N/K;chi=sum((v-E0)**2/E0 for v in c.values());print('chi2',chi,'df',K-1,'z',(chi-K+1)/math.sqrt(2*(K-1)))
d=collections.Counter((b-a)%K for a,b in zip(s,s[1:]));print('diff0',d[0],'exp',N/K)
print('dups of number',collections.Counter(int(a[1])%27 for a in q).most_common(3))
print('gaps s',[int(b[3])-int(a[3]) for a,b in zip(q,q[1:])][:40])
al='ABCDEFGHIJKLMNOPQRSTUVWXYZ_'
rk={v:i for i,v in enumerate(sorted(c))};print(''.join(al[rk[x]] for x in s))
