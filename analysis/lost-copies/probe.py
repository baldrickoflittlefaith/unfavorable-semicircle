"""Asks each address on standard input once (first 200 kB only) and prints code, type, length, final host, title. One request a second. python3 -I probe.py < list > out"""
import sys,re,time,html,urllib.request,urllib.error
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64; rv:130.0) Gecko/20100101 Firefox/130.0','Accept-Language':'en'}
stopped=set()
for u in map(str.strip,sys.stdin):
    if not u: continue
    host=u.split('/')[2]
    if host in stopped: print(u,'not asked: the site had refused',sep='\t'); continue
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30); code=r.status
    except urllib.error.HTTPError as e: r=e; code=e.code
    except Exception as e: print(u,'error',type(e).__name__,str(e)[:80],sep='\t',flush=True); time.sleep(1); continue
    try: b=r.read(200000)
    except Exception: b=b''
    m=re.search(rb'<title[^>]*>(.*?)</title>',b,re.S|re.I)
    t=html.unescape(m.group(1).decode('utf-8','replace')).strip()[:100] if m else ''
    h=r.headers
    print(u,code,h.get('content-type','')[:40],h.get('content-length',''),r.url.split('/')[2],h.get('content-disposition','')[:120],t,sep='\t',flush=True)
    if code in(429,403) and host not in('www.dropbox.com',): stopped.add(host)
    time.sleep(1.1)
