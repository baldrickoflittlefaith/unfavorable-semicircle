import sys;sys.path.insert(0,'/tmp/work/tools')
import g,re,os
O='/path/to/unfavorable-semicircle/sources/web-finds/youtube-wayback-watch/';os.makedirs(O,exist_ok=True)
L=open(g.S+'/tags.log','a')
for i in open(g.S+'/tagids').read().split():
    a=f'https://web.archive.org/cdx/search/cdx?url=https://www.youtube.com/watch?v={i}&to=20160226&fl=timestamp,original,statuscode,length&filter=statuscode:200&limit=5'
    s,b=g.get(a,gap=2.5,tries=2,timeout=25);t=b.decode('utf8','replace').split('\n')[0].split() if s==200 else []
    r=''
    if len(t)>=3:
        u=f'https://web.archive.org/web/{t[0]}id_/{t[1]}';s2,h=g.get(u,gap=2.5,tries=2,timeout=40)
        if s2==200:
            open(O+t[0]+'_'+i+'.html','wb').write(h);h=h.decode('utf8','replace')
            r=u+' TITLE '+str(re.findall(r'<meta name="title" content="([^"]*)"',h)[:1])+' META '+str(re.findall(r'<meta name="keywords" content="([^"]*)"',h)[:1])+' JS '+str(re.findall(r'"keywords":"([^"]*)"',h)[:1])+' OG '+str(re.findall(r'og:video:tag" content="([^"]*)"',h))+' DESC '+str(re.findall(r'<meta name="description" content="([^"]*)"',h)[:1])
        else: r=f'{u} fetch {s2}'
    L.write(f'{i}\t{a}\t{s}\t{r}\n');L.flush()
L.write('DONE\n')
