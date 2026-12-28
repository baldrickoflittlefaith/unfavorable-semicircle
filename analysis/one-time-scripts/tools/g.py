import fcntl,sys,os,time,hashlib,urllib.request,urllib.parse,urllib.error
S='/tmp/work'
UA='research-script/1.0'
last={}
def get(url,**k):
    p=S+'/cache/'+hashlib.sha1(url.encode()).hexdigest()
    if os.path.exists(p) and not k.get('refresh'): return 200,open(p,'rb').read()
    h=urllib.parse.urlsplit(url).netloc
    t=k.pop('tries',6);r=(0,b'')
    for i in range(t):
        with open(S+'/cache/lock_'+h,'w') as f:
            fcntl.flock(f,fcntl.LOCK_EX)
            r=_get(url,tries=1,**k); time.sleep(k.get('gap',4))
        if r[0] in (200,400,401,403,404,410,451): return r
        time.sleep(min(20*(i+1),90))
    return r
def _get(url,gap=4,tries=6,timeout=60,refresh=False,minsize=0):
    p=S+'/cache/'+hashlib.sha1(url.encode()).hexdigest()
    if os.path.exists(p) and not refresh: return 200,open(p,'rb').read()
    h=urllib.parse.urlsplit(url).netloc
    st=0;b=b''
    for i in range(tries):
        w=last.get(h,0)+gap-time.time()
        if w>0: time.sleep(w)
        try:
            r=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=timeout)
            b=r.read();st=r.status;last[h]=time.time()
            if b'Temporarily Offline' in b[:400]: st=503;raise IOError('offline')
            open(p,'wb').write(b);return st,b
        except urllib.error.HTTPError as e:
            last[h]=time.time();st=e.code;b=e.read()[:500]
            if st in(400,401,403,404,410,451): return st,b
        except Exception as e:
            last[h]=time.time();b=str(e).encode()
    return st,b
if __name__=='__main__':
    s,b=get(sys.argv[1]);sys.stderr.write(f'{s} {len(b)}\n');sys.stdout.buffer.write(b)
