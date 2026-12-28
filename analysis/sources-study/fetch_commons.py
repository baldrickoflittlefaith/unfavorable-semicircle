"""Download small versions of Wikimedia images uploaded before a date.
usage: fetch_commons.py outdir (page:TITLE@YYYY-MM-DD | cat:NAME | search:WORDS) [max] [width]
outdir must be new. Writes sources.tsv (file, original size, upload date, page)."""
import sys, json, time, urllib.request, urllib.parse, pathlib, re
out=pathlib.Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=False); what=sys.argv[2]; N=int(sys.argv[3]) if len(sys.argv)>3 else 100; W=int(sys.argv[4]) if len(sys.argv)>4 else 500
UA={'User-Agent':'image-comparison-script/1.0 (python-urllib)'}
def get(u):
    for t in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e:
            err=e; time.sleep(15*(t+1) if '429' in str(e) else 3)
    print('fail',u[:120],err); return None
def api(host,**q):
    q.update(format='json',formatversion=2); return json.loads(get(f'https://{host}/w/api.php?'+urllib.parse.urlencode(q)))
kind,arg=what.split(':',1); C='commons.wikimedia.org'; titles=[]; host=C
if kind=='page':
    t,d=arg.split('@'); host='en.wikipedia.org'
    r=api(host,action='query',prop='revisions',titles=t,rvlimit=1,rvstart=d+'T00:00:00Z',rvprop='ids|timestamp',redirects=1)['query']['pages'][0]['revisions'][0]; print(t,r)
    titles=['File:'+x for x in api(host,action='parse',oldid=r['revid'],prop='images')['parse']['images']]
elif kind=='cat': titles=[m['title'] for m in api(C,action='query',list='categorymembers',cmtitle='Category:'+arg,cmtype='file',cmlimit=500)['query']['categorymembers']]
elif kind=='tree':  # category and its subcategories, two levels, spread evenly
    seen=[arg]; level=[arg]; per=[]
    for depth in range(3):
        nxt=[]
        for c in level[:25]:
            r=api(C,action='query',list='categorymembers',cmtitle='Category:'+c,cmtype='file|subcat',cmlimit=200).get('query',{}).get('categorymembers',[])
            per.append([m['title'] for m in r if m['title'].startswith('File:')]); nxt+=[m['title'][9:] for m in r if m['title'].startswith('Category:') and m['title'][9:] not in seen]
        seen+=nxt; level=nxt
    while any(per) and len(titles)<N*1.3:
        for l in per:
            if l: titles.append(l.pop(0))
    titles=list(dict.fromkeys(titles))
else:
    for off in range(0,N,50): titles+=[m['title'] for m in api(C,action='query',list='search',srsearch=arg,srnamespace=6,srlimit=50,sroffset=off)['query']['search']]
titles=[t for t in titles if re.search(r'\.(jpe?g|png|tiff?|gif)$',t,re.I)]
info=[]
for i in range(0,len(titles),40):
    for p in api(host,action='query',prop='imageinfo',titles='|'.join(titles[i:i+40]),iiprop='url|size|timestamp|mime',iiurlwidth=W)['query']['pages']:
        if 'imageinfo' in p: info.append((p['title'],p['imageinfo'][0]))
n=0
with open(out/'sources.tsv','w') as f:
    for t,x in info:
        if n>=N or x['width']<200: continue
        first=x['timestamp']  # current version's date; old files can have later re-uploads, so keep all and note it
        b=get(x['url'] if x['width']<=W else x['thumburl']); time.sleep(0.25)
        if not b or len(b)>2e7: continue
        fn=f"{n:03d}"; (out/fn).write_bytes(b); n+=1
        f.write('\t'.join([fn,f"{x['width']}x{x['height']}",first,x['descriptionurl']])+'\n')
print(what,'titles',len(titles),'saved',n)
