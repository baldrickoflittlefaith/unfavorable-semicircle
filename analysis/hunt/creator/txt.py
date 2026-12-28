import sys,re,html
for p in sys.argv[1:]:
    t=open(p,errors='replace').read()
    m=re.search(r'<div[^>]*id="mw-content-text".*?(?=<div[^>]*(?:printfooter|catlinks)|$)',t,re.S)
    t=m.group(0) if m else t
    t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>','',t); t=html.unescape(t); t=re.sub(r'\n\s*\n+','\n',t)
    print('=====',p.split('/')[-1]); print(t[:14000])
