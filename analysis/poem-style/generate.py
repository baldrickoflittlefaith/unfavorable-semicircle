"""Makes the texts of all classes, 133 words each. Writes OUT/texts.json: {'train':{class:[text]},'test':{...},'probe':{...}}; a text is a list of lines of words."""
import sys,os,json,random,pickle; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from collections import defaultdict,Counter
from texts import *
from reference import FUNC
R=pickle.load(open(f'{OUT}/ref.pkl','rb')); cl=R['cl']
TRAIN={'HV':['Kipling','Hardy','Wilde'],'HF':['Imag15','Crane1','Crane2','Stevens','Amer22'],'HA':['child','students','soldier1','soldier3']}
TEST={'HV':['Emerson','Chesterton'],'HF':['Imag16','Cummings','Fletcher'],'HA':['prison','soldier2','students2']}
ALLB={**HV,**HF,**HA}
def human(names,n,seed):
    e=[excerpts(ALLB[k],30,seed) for k in names]; out=[];i=0
    while len(out)<n and i<30:
        for x in e:
            if i<len(x) and len(out)<n: out.append(x[i])
        i+=1
    return out
def stream(ids):
    s=[]
    for n in ids:
        for p in poems(n):
            s.append('\n\n')
            for l in p:
                w=toks(l)
                if w: s+=w+['\n']
    return s
class Chain:
    def __init__(c,s,n):
        c.n=n; c.t=defaultdict(list)
        for i in range(len(s)-n): c.t[tuple(s[i:i+n])].append(s[i+n])
        c.st=[tuple(s[i:i+n]) for i in range(len(s)-n) if s[i]=='\n\n']
    def text(c,rnd,words=133):
        k=rnd.choice(c.st); L=[[]]; q=list(k)
        def put(w):
            if w in('\n','\n\n'):
                if L[-1]: L.append([])
            else: L[-1].append(w)
        for w in k: put(w)
        while sum(map(len,L))<words+30:
            f=c.t.get(tuple(q[-c.n:]))
            if not f: q=list(rnd.choice(c.st)); [put(w) for w in q]; continue
            w=rnd.choice(f); q.append(w); put(w)
        return cut([l for l in L if l],words)
def template(s,rnd,words=133,nf=6):
    lines=[];cur=[]
    for w in s:
        if w in('\n','\n\n'):
            if 4<=len(cur)<=9: lines.append(cur)
            cur=[]
        else: cur.append(w)
    bag=defaultdict(list)
    for w in s:
        if w in cl: bag[cl[w]].append(w)
    fr=[l for l in rnd.sample(lines,400) if sum(w not in FUNC for w in l)>=2 and all(w in FUNC or w in cl for w in l)][:nf]
    out=[]
    while sum(map(len,out))<words: out.append([w if w in FUNC else rnd.choice(bag[cl[w]]) for w in rnd.choice(fr)])
    return cut(out,words)
def net(which,temp,n):
    o=[]
    for t in json.load(open(f'{OUT}/net_{which}.json'))[temp]:
        e=cut([toks(x) for x in t.split('\n')[1:] if toks(x)])
        if e: o.append(e)
        if len(o)==n: break
    return o
def stein(n,rnd):
    L=[]
    for p in paras(STEIN)[40:]:
        s=' '.join(p)
        if s.isupper() or len(s)<60 or 'Gutenberg' in s: continue
        for q in re.split(r'[.,;?]',s):
            w=toks(q)
            while len(w)>12: L.append(w[:8]); w=w[8:]
            if w: L.append(w)
    out=[]
    for _ in range(n): i=rnd.randrange(len(L)-60); out.append(cut(L[i:]))
    return out
def badness(l):
    k=[w if w in FUNC else cl.get(w,'?') for w in l]; t=list(zip(k,k[1:],k[2:]))
    return (sum(R['k3'].get(x,0)==0 for x in t)+sum(a==b for a,b in zip(l,l[1:]))+3*('?' in k)+(l[-1] in FUNC))/max(len(t),1) if len(l)>3 else 9
def curated(lines,rnd):
    l=rnd.sample(lines,190); l.sort(key=badness); l=l[:22]; rnd.shuffle(l); return cut(l+l)
def main():
    rnd=random.Random(7); D={'train':{},'test':{},'probe':{}}
    for k in TRAIN: D['train'][k]=human(TRAIN[k],60,1); D['test'][k]=human(TEST[k],20,1)
    for part,ids,w,n in (('train',GENA,'A',60),('test',GENB,'B',20)):
        s=stream(ids); print(w,'words',len(s))
        for o in(1,2,3): c=Chain(s,o); D[part][f'M{o}']=[c.text(rnd) for _ in range(n)]
        D[part]['C']=net(w,'0.7',n//2)+net(w,'1.0',n//2)
        D[part]['T']=[template(s,rnd) for _ in range(n)]
    c=Chain(s,3); l3=[l for _ in range(80) for l in c.text(rnd)[:-1]]
    lc=[toks(x) for t in json.load(open(f'{OUT}/net_B.json'))['0.7']+json.load(open(f'{OUT}/net_A.json'))['0.7'] for x in t.split('\n')[1:-1] if toks(x)]
    D['probe']['S']=stein(20,rnd); D['probe']['K']=[curated(l3,rnd) for _ in range(10)]+[curated(lc,rnd) for _ in range(10)]
    D['probe']['POEM']=[[toks(x) for x in POEM]]; D['probe']['LONG']=[[toks(x) for x in LONG]]
    json.dump(D,open(f'{OUT}/texts.json','w'))
    for p in D:
        for k in D[p]:
            print(p,k,len(D[p][k]),'bad' if any(sum(map(len,t))!=133 for t in D[p][k]) else ''); print('    ',' / '.join(' '.join(l) for l in D[p][k][-1])[:400])
if __name__=='__main__': main()
