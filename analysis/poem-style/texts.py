"""Books -> clean lines; classes and excerpts. Every other program imports this. Folder of the downloaded books: argument --books or POEM_BOOKS."""
import os,re,random,glob
BOOKS=os.environ.get('POEM_BOOKS','books')          # one folder per book, NUMBER/NUMBER.txt
HELD=os.environ.get('POEM_HELD','../widths-and-delock/public')   # six books held by the project
OUT=os.environ.get('POEM_OUT','work')
POEM="""By the swing of the square man
the tide of the seawater
seeps beneath the hidden rock
In the murkiness a generation will soon arrive
Violet orange often
gives rise to the the blue moon of yesteryear
A day in a drop, is an ocean in a monsoon
To generate clouds a storm becomes frightened.
A synchronized system is well distilled.
While, truth is carefully allocated
Such is a message of a simple thing.
A source of lost ancient wishes.
The time of tommorow is the bed of tracks
Hidden best of all is the distortion in flesh
The aggregate is abrasive, the
A time for new ages, comes wind of silence
For the lost past, is a answer to hope
The future has penmanship,
Ink of its work has already been split.""".split('\n')
LONG=list(POEM); LONG[14]='The aggregate is abrasive the bureaucracy belated'; LONG[15]='A time for new ages comes at a cost and wind of silence'
HV={'Kipling':7846,'Hardy':3167,'Emerson':12843,'Wilde':1057,'Chesterton':12037}
HF={'Crane1':40786,'Crane2':9870,'Imag15':30276,'Imag16':37469,'Stevens':78743,'Cummings':77021,'Fletcher':38857,'Amer22':25880}
HA={'child':1612,'students':10596,'prison':45674,'soldier1':40379,'soldier2':66362,'soldier3':13886,'students2':36508}
GENA=[2619,2620]; GENB=[1322,1280,1246,60337]
STEIN=15396
REFVERSE=[2621,2622]; REFPROSE=[8813,1858,3047,2944,887,470,73,9497]
PAIRS={'Whitman':(1322,8813),'Kipling':(7846,1858),'Hardy':(3167,3047),'Emerson':(12843,2944),'Wilde':(1057,887),'Chesterton':(12037,470),'Crane':(40786,73),'Lawrence':(60337,9497)}
def raw(n): return strip(open(f'{BOOKS}/{n}/{n}.txt',encoding='utf-8',errors='replace').read())
def strip(t):
    t=t.replace('\r','')
    a=re.search(r'\*\*\* ?START OF TH.*?\*\*\*',t,re.S); b=re.search(r'\*\*\* ?END OF TH',t)
    return t[a.end() if a else 0:b.start() if b else len(t)]
def toks(s):
    s=s.lower().replace('\u2019',"'").replace('\u2018',"'").replace('_','')
    return [w for w in (x.strip("'") for x in re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*",s)) if w]
def paras(n):
    return [p.split('\n') for p in re.split(r'\n\s*\n',raw(n))]
FRONT=re.compile(r'transcriber|copyright|contents|publish|printed|edition|preface|introduc|illustrat|footnote|note:|project gutenberg|reprint',re.I)
def isverse(p):
    L=[x.rstrip() for x in p if x.strip()]
    if len(L)<3: return False
    s=' '.join(L)
    if FRONT.search(s) or re.search(r'\.\s*\.\s*\.\s*\d|\s{3,}\d+$|\[|\d{2,}',s,re.M): return False
    if sum(c.isupper() for c in s)>0.25*sum(c.isalpha() for c in s): return False
    n=sorted(len(x.strip()) for x in L[:-1])
    if n[len(n)//2]>62: return False                      # wrapped prose
    if sum(1 for x in L if x.strip()[:1].isupper())<0.2*len(L): return False
    if re.search(r'\s\d+$',L[0]): return False            # lists of contents
    return True
def poems(n):
    """runs of consecutive verse paragraphs, as lists of lines; line numbers and headings dropped"""
    ps=paras(n); k=len(ps); out=[]; cur=[]
    for i,p in enumerate(ps):
        if i<0.02*k: continue
        if isverse(p): cur+= [re.sub(r'\s+\d+$','',x.strip()) for x in p if x.strip()]
        elif len([x for x in p if x.strip()])>0:
            if cur: out.append(cur); cur=[]
    if cur: out.append(cur)
    return out
def excerpts(n,k,seed,nw=133):
    """k non-overlapping stretches of nw words, from the start of a line; a poem boundary may be crossed only when poems are short"""
    rnd=random.Random(seed*100003+n)
    lines=[]
    for p in poems(n): lines+=[('S' if i==0 else '',toks(x)) for i,x in enumerate(p) if toks(x)]
    starts=[i for i,(s,_) in enumerate(lines) if s]
    rnd.shuffle(starts); used=set(); out=[]
    allst=starts+rnd.sample(range(len(lines)),len(lines))
    for s in allst:
        e=[];c=0;j=s
        while j<len(lines) and c<nw:
            if j in used: break
            w=lines[j][1][:nw-c]; e.append(w); c+=len(w); j+=1
        if c==nw:
            used.update(range(s,j)); out.append(e)
            if len(out)==k: break
    return out
def cut(lines,nw=133):
    e=[];c=0
    for l in lines:
        if c>=nw: break
        w=l[:nw-c]
        if w: e.append(w); c+=len(w)
    return e if c==nw else None
def held():
    return {os.path.basename(f)[:-4]:strip(open(f,encoding='utf-8',errors='replace').read()) for f in sorted(glob.glob(HELD+'/*.txt'))}
if __name__=='__main__':
    for d in (HV,HF,HA,{'stein':STEIN,'A1':2619,'A2':2620,'B1':1322,'B2':1280,'B3':1246,'B4':60337}):
        for k,n in d.items():
            ps=poems(n); L=[x for p in ps for x in p]
            e=excerpts(n,30,1)
            print(k,n,'poems',len(ps),'lines',len(L),'words',sum(len(toks(x)) for x in L),'excerpts',len(e))
            for x in e[:2]: print('   ',' / '.join(' '.join(l) for l in x)[:330])
    print(sum(map(len,map(toks,POEM))),sum(map(len,map(toks,LONG))))
