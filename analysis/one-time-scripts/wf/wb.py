"""usage: wb.py outdir < lines 'timestamp url name'  - polite Wayback raw downloader"""
import sys,os,time,urllib.request,urllib.error
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for l in sys.stdin:
    ts,u,n=l.split()[:3]; p=os.path.join(out,n)
    if os.path.exists(p): continue
    for k in range(5):
        try:
            r=urllib.request.urlopen(urllib.request.Request(f"https://web.archive.org/web/{ts}id_/{u}",headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64)","Accept-Encoding":"gzip"}),timeout=180)
            b=r.read()
            if b[:2]==b'\x1f\x8b' and not u.endswith('gz'):
                import gzip; b=gzip.decompress(b)
            if b'Temporarily Offline' in b[:300]: raise IOError('offline')
            open(p,'wb').write(b); print('ok',n,len(b),r.url if ts not in r.url else ''); break
        except urllib.error.HTTPError as e:
            print('http',e.code,n)
            if e.code in(404,403): break
            time.sleep(45*(k+1))
        except Exception as e: print('err',n,e); time.sleep(45*(k+1))
    time.sleep(5)
