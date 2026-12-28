from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import zipfile,re,html,csv,datetime as D,collections
W=PROJECT + '/sources/web-finds';P=PROJECT
z=zipfile.ZipFile(W+'/google-sheets/1v8QMBkjsx_nonbrill_in_number_order.xlsx')
ss=[html.unescape(re.sub(r'<[^>]+>','',x)) for x in re.findall(r'(?s)<si>(.*?)</si>',z.read('xl/sharedStrings.xml').decode())]
R=[]
for r in re.findall(r'(?s)<row .*?</row>',z.read('xl/worksheets/sheet1.xml').decode())[1:]:
    c={}
    for a,b in re.findall(r'(?s)<c r="([A-Z])\d+"([^>]*>.*?</c>)',r):
        v=re.search(r'<v>(.*?)</v>',b)
        if v: c[a]=ss[int(v[1])] if 't="s"' in b.split('>')[0] else v[1]
    R.append(c)
def t(x):
    try: return (D.datetime(1899,12,30)+D.timedelta(days=float(x))).isoformat(sep=' ',timespec='seconds')
    except: return x
R=[r for r in R if r.get('B')]
title={}
for x in csv.DictReader(open(P+'/transcripts/retranscribed.csv')): title[x['youtube_id']]=x['title']
nb={k for k,v in title.items() if not re.match(r'♐\s*BRILL \d+',v)}
S={r['B']:r for r in R}
print(len(R),len(S),len(nb)); print('not ours:'); [print(k,r.get('A'),t(r.get('C')),{q:v for q,v in r.items() if q>'C'}) for k,r in S.items() if k not in title]
print('ours, not sheet:',[(k,title[k]) for k in nb if k not in S][:20])
print('title mismatch',[(k,title[k],S[k].get('A')) for k in nb if k in S and re.sub(r'\D','',title[k]).lstrip('0')!=re.sub(r'\D','',S[k].get('A','').removesuffix('.0')).lstrip('0')][:15])
m={}
for l in open(P+'/sources/community-wiki/docs/og_manifest.csv',errors='replace'):
    q=re.match(r'^(\d+),(\d+),(\d+),.*-([\w-]{11})\.\w+$',l.strip())
    if q: m[q[4]]=(q[2],int(q[3]))
off=collections.Counter()
for k,r in S.items():
    if k in m:
        try: off[round(((D.datetime(1899,12,30)+D.timedelta(days=float(r['C'])))-D.datetime(1970,1,1)).total_seconds()-m[k][1])//10*10]+=1
        except Exception: pass
print(off.most_common(8)); print('notes',sum(1 for r in R if r.get('D')),sum(1 for r in R if r.get('E')),sum(1 for r in R if r.get('F')))
c=collections.Counter(t(r['C'])[:10] for r in R); print(sorted(c.items()))
with open(W+'/google-sheets/nonbrill_database_2016-02-23.tsv','w') as f:
    f.write('title\tyoutube_id\tupload_time_as_listed\taudio\tvideo\tnotes\n'); [f.write('\t'.join(str(x) for x in(r.get('A',''),r['B'],t(r.get('C','')),r.get('D',''),r.get('E',''),r.get('F','')))+'\n') for r in R]
