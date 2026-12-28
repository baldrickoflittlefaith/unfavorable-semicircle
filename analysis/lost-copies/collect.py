"""Collects every outside address in the saved Reddit threads and community wiki. Usage: python3 -I collect.py FOLDER... > addresses-raw.tsv"""
import sys,re,os,html,collections
from urllib.parse import urlsplit,unquote
rx=re.compile(r'(?:https?://|www\.)[^\s<>"\'\]\\|`]+',re.I)
bare=re.compile(r'(?<![\w/.@])((?:mega\.(?:co\.)?nz|drive\.google\.com|docs\.google\.com|dropbox\.com|imgur\.com|i\.imgur\.com|vid\.me|github\.com|pastebin\.com|mediafire\.com|soundcloud\.com|archive\.org|clyp\.it|puu\.sh|my\.mixtape\.moe|a\.pomf\.\w+|gfycat\.com|vocaroo\.com|streamable\.com|sendspace\.com|zippyshare\.com|1drv\.ms|onedrive\.live\.com)/[^\s<>"\'\]\\|`]+)',re.I)
seen=collections.defaultdict(set)
for root in sys.argv[1:]:
    for d,_,fs in os.walk(root):
        for f in fs:
            p=os.path.join(d,f)
            if os.path.getsize(p)>30e6: continue
            b=open(p,'rb').read()
            if b'\0' in b[:4000]: continue
            t=html.unescape(b.decode('utf-8','replace'))
            for m in list(rx.finditer(t))+list(bare.finditer(t)):
                u=m.group(0).rstrip('.,;:!*_')
                while u.endswith(')') and u.count('(')<u.count(')'): u=u[:-1].rstrip('.,;:')
                seen[u].add(os.path.relpath(p,root))
for u,fs in sorted(seen.items(),key=lambda x:(urlsplit(x[0] if '//' in x[0] else '//'+x[0]).netloc.lower() if '[' not in x[0] else x[0],x[0])):
    print(u,len(fs),' '.join(sorted(fs)[:3]),sep='\t')
