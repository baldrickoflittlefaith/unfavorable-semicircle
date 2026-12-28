"""Matches the channel's known video ids with every YouTube watch page listed in Common Crawl's public index.
python3 -I cc_watch.py IDS.txt CRAWL... ; reads only the part of each index that holds youtube.com/watch."""
import sys,time,urllib.request,zlib,re
B='https://data.commoncrawl.org/cc-index/collections/'
ids={l.strip() for l in open(sys.argv[1]) if len(l.strip())==11}
def rng(u,a,b):
    time.sleep(1.1); r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Range':f'bytes={a}-{b}'}),timeout=300); return r.read(),int(r.headers['Content-Range'].split('/')[1])
def find(u,size,p):
    lo,hi=0,size
    while hi-lo>20000:
        m=(lo+hi)//2; k=rng(u,m,m+4000)[0].split(b'\n')[1].split(b' ')[0].decode('utf8','replace')
        if k<p: lo=m
        else: hi=m
    return lo
rx=re.compile(r'[?&]v=([\w-]{11})')
for c in sys.argv[2:]:
    try:
        u=B+c+'/indexes/cluster.idx'; s=rng(u,0,10)[1]
        a=find(u,s,'com,youtube)/watch'); b=find(u,s,'com,youtube)/watchA'.lower().replace('watcha','watch~'))
        L=[l.split('\t') for l in rng(u,a,b+20000)[0].decode('utf8','replace').split('\n')[1:-1]]
        i=[k for k,l in enumerate(L) if l[0].startswith('com,youtube)/watch')]
        L=L[max(0,i[0]-1):i[-1]+1]; n=hit=0; seen=set()
        for f in dict.fromkeys(l[1] for l in L):
            q=[l for l in L if l[1]==f]; o=int(q[0][2]); d=rng(B+c+'/indexes/'+f,o,int(q[-1][2])+int(q[-1][3])-1)[0]
            for l in q:
                p=int(l[2])-o
                for line in zlib.decompress(d[p:p+int(l[3])],31).decode('utf8','replace').splitlines():
                    if not line.startswith('com,youtube)/watch'): continue
                    n+=1; m=rx.search(line.split('"url"',1)[-1])
                    if m:
                        seen.add(m.group(1))
                        if m.group(1) in ids: hit+=1; print('HIT',c,line[:700],sep='\t')
        print(c,'watch pages listed',n,'different videos',len(seen),'of the channel',hit,sep='\t',flush=True)
    except Exception as e: print(c,'error',repr(e),sep='\t',flush=True)
