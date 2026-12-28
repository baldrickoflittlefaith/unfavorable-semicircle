import sys;sys.path.insert(0,'/tmp/work/tools')
import g,csv,subprocess
W='/path/to/unfavorable-semicircle/sources/web-finds/'
rows=[['Reddit 47hiue, 25 Feb 2016','7IukFfqUaew']]+[r for r in csv.reader(open(W+'lost_brill_ids_and_others.tsv'),delimiter='\t')][1:]
L=open(g.S+'/ids2.log','a')
for r in rows:
    i=r[1]
    if len(i)!=11: continue
    for u in (f'youtube.com/watch?v={i}',):
        a=f'https://web.archive.org/cdx/search/cdx?url={u}&fl=timestamp,original,statuscode,mimetype&to=2018&limit=20'
        s,b=g.get(a,gap=2.5,tries=2,timeout=20)
        t=b.decode('utf8','replace').strip() if s==200 else ''
        L.write(f'{r[0]}\t{a}\t{s}\t{len(t.splitlines())}\t{" ; ".join(t.splitlines()[:4])}\n');L.flush()
L.write('DONE\n')
