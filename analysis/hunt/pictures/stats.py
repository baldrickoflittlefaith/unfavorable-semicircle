import csv,collections,re
R=list(csv.DictReader(open('/tmp/work/hunt/videos.csv')))
g=collections.defaultdict(list)
for r in R:g[(r['series'],r['season'])].append(r)
for k,v in g.items():
    print(k,len(v),v[0]['time_utc_epoch'],v[-1]['time_utc_epoch'],repr(v[0]['title']),v[0]['path'][-60:],''.join(r['char'][:1] for r in v[:40]), 'nocol',sum(r['r']=='' for r in v))
