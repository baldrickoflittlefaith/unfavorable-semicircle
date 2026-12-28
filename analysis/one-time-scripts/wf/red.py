import json,urllib.request,urllib.parse,time,sys
out=sys.argv[1]
def get(kind,**q):
    after=0; seen={}
    while True:
        u=f"https://arctic-shift.photon-reddit.com/api/{kind}/search?"+urllib.parse.urlencode({**q,'limit':100,'sort':'asc','after':after})
        for k in range(5):
            try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=90))['data'];break
            except Exception as e: print(e,file=sys.stderr); time.sleep(10*(k+1)); d=None
        if not d: break
        new=[x for x in d if x['id'] not in seen]
        for x in new: seen[x['id']]=x
        after=int(d[-1]['created_utc'])
        if not new: break
        if len(d)<100: break
        time.sleep(.7)
    return list(seen.values())
for kind in('posts','comments'):
    r=get(kind,subreddit='UnfavorableSemicircle'); json.dump(r,open(f'{out}/UnfavorableSemicircle_{kind}.json','w')); print(kind,len(r))
