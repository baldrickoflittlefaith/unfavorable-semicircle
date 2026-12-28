import sys;sys.path.insert(0,'/tmp/work/tools')
import g,urllib.parse
ids=[l.strip() for l in open(g.S+'/colls.txt') if l[8:12]>='2015' and l[8:12].isdigit() and l.strip()>='CC-MAIN-2015-14']
Q=['*.unfavorablesemicircle.com','youtube.com/channel/UClZgZSNNQkhncRVj6lmNpWw*','youtube.com/channel/UCLEBJyqL1KKsKKz_aBqfPaQ*','reddit.com/r/UnfavorableSemicircle*','ufsc.wikia.com/*','ufsc.fandom.com/*','tomasf.se/projects/semi*','twitter.com/unfavorablesemi*','youtube.com/user/unfavorablesemicircle*']
early=[i for i in ids if i<'CC-MAIN-2017-30'];late=[i for i in ids if i not in early]
out=open(g.S+'/cc_hits.txt','a');log=open(g.S+'/cc.log','a')
def q(i,p):
    s,b=g.get(f'https://index.commoncrawl.org/{i}-index?url={urllib.parse.quote(p,safe="*/")}&output=json',gap=3,tries=5)
    n=0
    if s==200:
        for l in b.decode('utf8','replace').splitlines():
            if l.startswith('{') and '"url"' in l: out.write(i+'\t'+p+'\t'+l+'\n');n+=1
    out.flush();log.write(f'{i} {p} {s} {n}\n');log.flush()
for i in early:
    for p in Q: q(i,p)
for i in late:
    for p in Q[:4]+Q[4:6]: q(i,p)
log.write('DONE\n')
