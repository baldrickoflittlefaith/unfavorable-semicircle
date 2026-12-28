import sys;sys.path.insert(0,'/tmp/work/tools')
import g,re
for i in sys.argv[1:]:
    c=[l.split() for l in open(g.S+'/cdx_reddit.txt') if f'comments/{i}/' in l]
    c=[x for x in c if '?' not in x[1]] or c
    c.sort(key=lambda x:len(x[1]))
    for x in c[:2]:
        a=f'https://web.archive.org/web/{x[0]}id_/{x[1]}'
        s,b=g.get(a,gap=2.5,tries=3);h=b.decode('utf8','replace')
        m=re.search(r'created-timestamp="([^"]*)"',h) or re.search(r'<time[^>]*datetime="([^"]*)"',h)
        print(i,s,m and m.group(1),a)
        if m: break
