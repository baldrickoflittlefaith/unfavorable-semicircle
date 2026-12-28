import csv,collections as C,datetime as D
R=[r for r in csv.DictReader(open('/tmp/work/hunt/videos.csv',encoding='utf-8')) if r['series']=='unnamed']
print(len(R)); print(C.Counter(r['char'] if len(r['char'])<30 else r['char'][:30] for r in R).most_common(70))
by=C.defaultdict(list)
for r in R: by[int(r['season'])].append(r)
f=lambda t:D.datetime.fromtimestamp(int(float(t)),D.UTC).strftime('%y-%m-%d %H:%M:%S')
for s,v in by.items():
    t=[int(float(r['time_utc_epoch'])) for r in v]; g=[b-a for a,b in zip(t,t[1:])]
    one=[r['char'] for r in v if len(r['char'])==1]
    ex=C.Counter(r['path'].rsplit('.',1)[-1] for r in v)
    print(s,len(v),f(t[0]),f(t[-1]),'med gap',sorted(g)[len(g)//2] if g else '','gaps>600:',sum(x>600 for x in g),'neg',sum(x<0 for x in g),'singles',len(one),'distinct',len(set(one)),dict(ex),C.Counter(r['char'][:25] for r in v if len(r['char'])!=1).most_common(6))
tt=C.Counter(r['number'] for r in R); print('repeat titles',sum(c>1 for c in tt.values()),tt.most_common(20)); print('nonnumeric',[r['title'] for r in R if not r['number'].isdigit()][:40]); print('leading zeros',sum(r['number'][0]=='0' for r in R), C.Counter(len(r['number']) for r in R))
