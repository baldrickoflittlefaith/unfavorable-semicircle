"""Free pictures from Wikimedia Commons.   python3 -I fetch.py LIST.tsv WORK [each] [width]
LIST has the columns id and search. Saves WORK/<id>-<n>.jpg|png and WORK/found.tsv (file, licence, author, page). Can be run again: subjects already fetched are skipped. Only public domain, CC0, CC BY, CC BY-SA. No login."""
import sys,csv,json,re,time,urllib.request,urllib.parse,pathlib
L,W=sys.argv[1],pathlib.Path(sys.argv[2]);N=int(sys.argv[3]) if len(sys.argv)>3 else 6;X=int(sys.argv[4]) if len(sys.argv)>4 else 800
W.mkdir(parents=True,exist_ok=True);UA={'User-Agent':'image-comparison-script/1.0 (python-urllib)'}
def get(u):
    for t in range(4):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e:err=e;time.sleep(12*(t+1) if '429' in str(e) else 3)
    print('fail',err);return None
tag=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>','',s or '')).strip()[:80]
total=0
with open(W/'found.tsv','a') as f:
    for r in csv.DictReader(open(L),delimiter='\t'):
        if list(W.glob(r['id']+'-*')):continue  # already here
        q=dict(action='query',format='json',formatversion=2,generator='search',gsrsearch='filetype:bitmap '+r['search'],gsrnamespace=6,gsrlimit=30,prop='imageinfo',iiprop='url|size|mime|extmetadata',iiurlwidth=X)
        n=0
        for t in range(12):  # the search is often "too busy"
            b=get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(q))
            if b and b'too-busy' not in b:break
            time.sleep(12)
        for p in sorted(json.loads(b).get('query',{}).get('pages',[]),key=lambda p:p['index']) if b else []:
            i=p['imageinfo'][0];m=i.get('extmetadata',{});lic=m.get('LicenseShortName',{}).get('value','')
            if n>=N:break
            if not re.match(r'(public domain|pd|cc0|cc by)',lic,re.I) or re.search(r'\b(nc|nd)\b',lic.lower()) or i['mime'] not in('image/jpeg','image/png') or min(i['width'],i['height'])<400:continue
            d=get(i.get('thumburl') or i['url']);time.sleep(.4)
            if not d:continue
            fn=f"{r['id']}-{n}."+('png' if i['mime'].endswith('png') else 'jpg');(W/fn).write_bytes(d);total+=len(d);n+=1
            f.write('\t'.join([fn,lic,tag(m.get('Artist',{}).get('value')),i['descriptionurl']])+'\n')
        print(r['id'],n,total//10**6,'MB',flush=True)
        if total>90e6:print('limit');break
