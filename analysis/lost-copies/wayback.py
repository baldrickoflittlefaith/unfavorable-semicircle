"""Looks up addresses (standard input) in the Wayback Machine's index. 'PREFIX*' lists everything below. python3 -I wayback.py < list > out"""
import sys,time,urllib.request,urllib.parse
for u in map(str.strip,sys.stdin):
    if not u: continue
    for t in range(4):
        try:
            r=urllib.request.urlopen(urllib.request.Request('https://web.archive.org/cdx/search/cdx?fl=timestamp,original,statuscode,mimetype,length&limit=40&url='+urllib.parse.quote(u,safe='*'),headers={'User-Agent':'Mozilla/5.0'}),timeout=90).read().decode('utf8','replace'); 
            print('##',u,'none' if not r.strip() else '',flush=True); print(r,end='',flush=True); break
        except Exception as e: err=e; time.sleep(15)
    else: print('##',u,'NO ANSWER',err,flush=True)
    time.sleep(1.5)
