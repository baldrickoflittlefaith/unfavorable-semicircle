"""Download small versions from the public NASA image library. usage: fetch_nasa.py outdir "query" [max] ; only items dated before Feb 2016"""
import sys,json,time,urllib.request,urllib.parse,pathlib
out=pathlib.Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=False); N=int(sys.argv[3]) if len(sys.argv)>3 else 100
def get(u):
    try: return urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(u,safe=':/?&=%~+'),headers={'User-Agent':'image-comparison-script/1.0'}),timeout=60).read()
    except Exception as e: print('fail',u[:100],e)
n=0;page=1
with open(out/'sources.tsv','w') as f:
    while n<N and page<6:
        r=get('https://images-api.nasa.gov/search?'+urllib.parse.urlencode(dict(q=sys.argv[2],media_type='image',year_end=2016,page=page))); page+=1
        if not r: break
        items=json.loads(r)['collection']['items']
        if not items: break
        for it in items:
            d=it['data'][0]
            if n>=N or d['date_created']>'2016-02-14' or not it.get('links'): continue
            b=get(it['links'][0]['href'].replace('~medium','~small')) ; time.sleep(0.1)
            if b and b[:2]==b'\xff\xd8': fn=f'{n:03d}'; (out/fn).write_bytes(b); n+=1; f.write('\t'.join([fn,d['date_created'][:10],d['nasa_id'],d.get('title','')[:100].replace('\n',' ').replace('\t',' ')])+'\n')
print(sys.argv[2],n)
