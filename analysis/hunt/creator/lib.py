import csv,datetime as D,collections as C
S='/tmp/work/hunt/'
AL='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
R=[r for r in csv.DictReader(open(S+'videos.csv',encoding='utf-8')) if r['series']=='unnamed']
f=lambda t:D.datetime.fromtimestamp(int(float(t)),D.UTC).strftime('%y-%m-%d %H:%M:%S')
sh=lambda c:c if len(c)==1 else ('*' if c.startswith('ABCD') else '_')
by=C.defaultdict(list)
for r in R:
    r['t']=int(float(r['time_utc_epoch'])); r['c']=sh(r['char']); by[int(r['season'])].append(r)
