"""Asks the public search over video archives (findyoutubevideo.thetechrobo.ca) for each video id. python3 -I finder.py LIST.tsv > finder.tsv ; column 2 of the list is the id."""
import sys,json,time,urllib.request
for l in open(sys.argv[1],encoding='utf-8'):
    f=l.rstrip('\n').split('\t')
    if len(f)<2 or len(f[1])!=11: continue
    try:
        j=json.load(urllib.request.urlopen(urllib.request.Request('https://findyoutubevideo.thetechrobo.ca/api/v4/'+f[1],headers={'User-Agent':'Mozilla/5.0'}),timeout=90))
        k=j['keys']; yes=[(x['name'],x['metaonly'],x['available']) for x in k if x['archived']]; err=[x['name'] for x in k if x['error']]
        print(f[0],f[1],len(k),yes or 'none','no answer: '+', '.join(err) if err else 'all answered',sep='\t',flush=True)
    except Exception as e: print(f[0],f[1],'error',e,sep='\t',flush=True)
    time.sleep(1.5)
