import json,urllib.request,urllib.parse,time,sys
n=0
for q in ("orbital sunset","earth limb station","clouds horizon","launch sky","moon rise"):
    r=json.loads(urllib.request.urlopen('https://images-api.nasa.gov/search?'+urllib.parse.urlencode(dict(q=q,media_type='image',year_end=2015))).read())['collection']['items'][:4]
    for it in r:
        u=it['links'][0]['href']
        for s in ('~large','~orig'):
            try:
                b=urllib.request.urlopen(urllib.parse.quote(u.replace('~thumb',s).replace('~medium',s).replace('~small',s),safe=':/?&=%~+'),timeout=60).read()
                if b[:2]==b'\xff\xd8' and len(b)<2e7: open(f'big/{n:02d}.jpg','wb').write(b); n+=1; print(n,q,it['data'][0]['nasa_id'],len(b)); break
            except Exception as e: pass
            time.sleep(1)
        time.sleep(1)
