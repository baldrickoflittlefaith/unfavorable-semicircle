"""Do the separate finds share words more often than chance? Plan and marks: CHECKS.txt.
Usage: POEM_BOOKS=folder of books python3 -B overlap.py     (run in this folder; books: ../poem-style/books.txt)"""
import sys,os,re,glob,random,math; sys.dont_write_bytecode=True
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here); sys.path.insert(0,'../poem-style')
import numpy as np
from collections import Counter,defaultdict
from texts import *
FUNC=set(re.search(r'FUNC=set\("""(.*?)"""',open('../poem-style/reference.py').read(),re.S)[1].split())
def stem(w):
    w=w.split("'")[0]
    for s in('ations','ation','ating','ated','ates','ate','ings','ing','ions','ion','ened','ies','ed','es','ly','s','e','y'):
        if w.endswith(s) and len(w)-len(s)>=3: return w[:-len(s)]
    return w
def st(q): return {stem(w) for w in q if w not in FUNC and len(w)>2}
P=[w for l in LONG for w in toks(l)]; NW=len(P)
TITLES=toks("""LOCK DELOCK OR PER QUOT BRILL RELOCK REDLOC ZUFCHO LONE WINGSET RETIO LIMIT SQEN RESQEN BRINE CREM FEND FOND LOVE JALVINSACH MAX TEND MALFORM RECOVER BROTHER HARVEST SLIM RAPID LOCUS CRIMP CLEAN FOLD BREADTH
 STEM UPRIGHT DIAGONAL MOTH GOLDEN DUAL HULL BROAD LANYARD BRING HOLDOUT RESET STRANGE YD LOYAL CULLET BELT RATE EL RIA LEE CAB MUL NIL DEPTH POINT unfavorable semicircle stabilitory newing""")
ART=toks("Art is a diverse range of human activities in creating visual, auditory or performing artifacts artworks, expressing the author's")
SHORT=toks("gold testing no results generation hours estab discon list sequence freebird i am not h there is always more real homesick static indef retsplit")
TW=toks("""got it basically right. outsider art, some puzzle some arg. webdriver inspired. a fine line between comprehensible and noise. stream of conscious, vague meanings. programming project & nothing exciting. meaningless poem unfound. not sure can be.
 nice work to all involved! love this oldthought If a single structured/voted list of questions is created somewhere (platform of your choosing) I will answer some of the top questions. Can't answer everything. Will start answering 1 week from today. Will answer here.""")
sP,sT,sA,sS,sW=map(st,(P,TITLES,ART,SHORT,TW)); MARK=0.05/3
print('words in POEM',NW,'| stems: POEM',len(sP),'TITLES',len(sT),'ART',len(sA),'SHORT',len(sS),'TWEETS',len(sW))
flat=lambda e:[x for l in e for x in l]
null=[st(flat(e)) for d in(HV,HF,HA) for n in d.values() for e in excerpts(n,8,3,NW)]
print('comparison stretches',len(null),'stems: median',int(np.median([len(x) for x in null])))
def crit(a):                                  # smallest score whose share of a is under the mark
    k=0
    while np.mean(a>=k)>=MARK: k+=1
    return k
def test(n,X):
    s=len(sP&X); a=np.array([len(x&X) for x in null])
    print(f'\nTEST {n}: list of {len(X)} stems. POEM shares {s} {sorted(sP&X)}; stretches median {np.median(a):.0f}, 95th {np.percentile(a,95):.0f}, highest {a.max()}; as many or more {np.mean(a>=s):.3f} (mark {MARK:.4f}); needed to pass {crit(a)}')
    return s
def power(size):
    verse={w:[st(flat(e)) for e in excerpts(PAIRS[w][0],12,9,NW)] for w in PAIRS}; rnd=random.Random(5); hit=[]; by={}; other=[]
    for w in PAIRS:
        q=[x for p in paras(PAIRS[w][1])[60:] for x in toks(' '.join(p))]; oth=[v for u in PAIRS if u!=w for v in verse[u]]; h=[]
        for _ in range(12):
            i=rnd.randrange(len(q)-3000); S=set(); j=i
            while len(S)<size: S|=st([q[j]]); j+=1
            a=np.array([len(v&S) for v in oth]); c=crit(a); h+=[len(v&S)>=c for v in verse[w]]; other+=list(a>=c)
        by[w]=np.mean(h); hit+=h
    print(f'   power with {size} stems: same writer passes {100*np.mean(hit):.0f}% of {len(hit)} ({", ".join(f"{w} {100*v:.0f}" for w,v in by.items())}); other writers {100*np.mean(other):.1f}%  -> {"can decide" if np.mean(hit)>=.5 else "TOO SHORT TO DECIDE"}')
U=sT|sA|sS; test(1,U); power(len(U)); 
c=Counter()
for n in REFPROSE+REFVERSE: c.update(x for p in paras(n) for x in toks(' '.join(p)))
for k,t in held().items():
    if 'gettysburg' not in k: c.update(toks(t))
cl=defaultdict(list)
for w,k in c.items():
    if w not in FUNC and len(w)>2: cl[int(math.log2(k))].append(w)
keep=lambda L:[w for w in L if w not in FUNC and len(w)>2]
def three(a,b,d): a,b,d=st(a),st(b),st(d); return len(a&b)+len(a&d)+len(b&d)
rnd=random.Random(1); draw=lambda L:[rnd.choice(cl[int(math.log2(c[w]))]) if c[w] else w for w in L]
kT,kS,kA=keep(TITLES),keep(SHORT),keep(ART); s=three(kT,kS,kA)
N=np.array([three(draw(kT),draw(kS),draw(kA)) for _ in range(10000)]); need=crit(N)
print(f'\nTEST 2: words known to the reference: TITLES {sum(c[w]>0 for w in kT)} of {len(kT)}, SHORT {sum(c[w]>0 for w in kS)} of {len(kS)}, ART {sum(c[w]>0 for w in kA)} of {len(kA)}')
print(f'   shared {s}: TITLES-SHORT {sorted(sT&sS)} TITLES-ART {sorted(sT&sA)} SHORT-ART {sorted(sS&sA)}; draws mean {N.mean():.3f}, highest {N.max()}; as many or more {np.mean(N>=s):.4f}; needed to pass, and smallest plant found, {need}')
test(3,sW); power(len(sW))
A=st(toks(open('../answers-page/walk/text-from-image.txt',encoding='utf-8').read())); cw=[]
for f in sorted(glob.glob('../../sources/community-wiki/docs/*.md')):
    if re.search('ANSWERS|AMA|June_2022',f): continue
    cw+=toks(re.sub(r'https?:\S+|\]\([^)]*\)|<[^>]*>|`[^`]*`',' ',open(f,encoding='utf-8',errors='replace').read()))
x=np.array([len(sW&st(cw[i:i+2150])) for i in range(0,len(cw)-2150,2150)])
print(f'\nCONTROL 4: TWEETS with ANSWERS {len(sW&A)}; with {len(x)} pieces of the community wiki median {np.median(x):.0f}, highest {x.max()}; as many or more {np.mean(x>=len(sW&A)):.2f}')
