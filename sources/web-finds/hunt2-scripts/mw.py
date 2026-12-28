import sys,re,html
h=open(sys.argv[1],encoding='utf8').read()
for p in re.findall(r'<page>[\s\S]*?</page>',h):
    t=html.unescape(re.search('<title>(.*?)</title>',p).group(1));revs=re.findall(r'<revision>[\s\S]*?</revision>',p)
    tx=[html.unescape((re.search(r'<text[^>]*>([\s\S]*?)</text>',r) or [0,''])[1] if re.search(r'<text[^>]*>([\s\S]*?)</text>',r) else '') for r in revs]
    ts=[re.search('<timestamp>(.*?)<',r).group(1)[:10] for r in revs]
    print(f'##### {t} | {len(revs)} revs {ts[0]}..{ts[-1]} | last {len(tx[-1])} max {max(map(len,tx))}')
    if len(sys.argv)>2: print(tx[-1][:int(sys.argv[2])])
