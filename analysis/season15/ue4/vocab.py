import glob,os,sys,collections,pickle;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import uasset as parse
rep={}
for l in open('urls.txt'):
    s,u=l.split();rep[s]=u.split('/')[3]+'/'+u.split('/')[4]
own=collections.defaultdict(set);nf=0;T={}
for f in glob.glob('heads/*'):
    k=os.path.basename(f)
    if '.' in k:continue
    try:o=parse.parse(open(f,'rb').read())
    except Exception:continue
    nf+=1;T[k]=(o['ver'],o['nc'],o['ic'],o['ec'],o['names'],o['no'])
    for n in o['names']:own[n].add(rep[k])
pickle.dump((T,{n:len(r) for n,r in own.items()}),open('vocab.pkl','wb'))
print(nf,len(own),sum(len(r)>1 for r in own.values()))
import collections as c;print(c.Counter(v[0] for v in T.values()).most_common(20));print(c.Counter((v[0],v[5]) for v in T.values()).most_common(30))
