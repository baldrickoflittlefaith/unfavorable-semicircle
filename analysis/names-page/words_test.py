"""How were the title words chosen? Plan and marks: CHECKS.txt.
Usage: python3 -B words_test.py     (needs numpy and wordfreq; the word lists are in ../hunt/kept/dictionary)"""
import re,glob,random,sys
from collections import Counter,defaultdict
import numpy as np
from wordfreq import zipf_frequency,top_n_list
D='../hunt/kept/dictionary/'; N=10000; MARK=.05/8; out=[]
def say(*a): s=' '.join(map(str,a)); print(s,flush=True); out.append(s)
word=lambda w: re.fullmatch('[a-z]{2,}',w)
HUN=sorted({w for l in open(D+'hunspell/en_US.dic',encoding='utf-8',errors='replace').read().split('\n')[1:] if word(w:=l.split('/')[0].strip())})
CRA=sorted({w for w in open(D+'cracklib/cracklib-small',encoding='utf-8',errors='replace').read().split() if word(w)})
H,C=set(HUN),set(CRA); LONG=sorted(H|C); TEXT='\n'.join(LONG)
Z={w:zipf_frequency(w,'en') for w in HUN}; z=lambda w: Z[w] if w in Z else zipf_frequency(w,'en')
rows=[l.rstrip('\n').split('\t') for l in open('titles.tsv',encoding='utf-8')][1:]
WORDS=[w.lower() for r in rows for w in r[0].split()]; FIRST=[(r[0].split()[0].lower(),r[1][:10]) for r in rows]
T=[w for w in WORDS if w in H]; NOT=[w for w in WORDS if w not in H and w not in C]
rng=np.random.default_rng(1); rnd=random.Random(1)
bylen=defaultdict(list)
for w in HUN: bylen[len(w)].append(w)
def two(x,a): a=np.asarray(a); return min(1,2*min((np.sum(a>=x)+1)/(len(a)+1),(np.sum(a<=x)+1)/(len(a)+1)))
def up(x,a): a=np.asarray(a); return (np.sum(a>=x)+1)/(len(a)+1)
v=lambda p: 'PASSES' if p<MARK else 'misses'
q=lambda a: f'{np.mean(a):.2f}, middle 95% {np.percentile(a,2.5):.2f} to {np.percentile(a,97.5):.2f}'
say('LISTS: HUN',len(HUN),'CRA',len(CRA)); say('TITLE WORDS',len(WORDS),'| titles',len(FIRST))
for name,f in (('in both',lambda w:w in H and w in C),('HUN only',lambda w:w in H and w not in C),('CRA only',lambda w:w in C and w not in H),('neither',lambda w:w not in H and w not in C)):
    g=[w for w in WORDS if f(w)]; say(f'  {name}: {len(g)}:',' '.join(g))
say('median Zipf of titles in HUN',np.median([z(w) for w in T]),'| each:',' '.join(f'{w} {z(w):.1f}' for w in sorted(T,key=z,reverse=True)))
say('Zipf of the others:',' '.join(f'{w} {z(w):.1f}' for w in WORDS if w not in H))
# ---- 1, 2, 6
def draw(L): return [rnd.choice(bylen[l]) for l in L]
def even(n): return rnd.sample(HUN,n)
freq1=np.zeros(26)
for w in HUN: freq1[ord(w[0])-97]+=1
freq1/=freq1.sum()
def chi(S): c=np.bincount([ord(w[0])-97 for w in S],minlength=26); e=len(S)*freq1; return float(((c-e)**2/e).sum())
ml=lambda S: np.mean([len(w) for w in S]); mz=lambda S: np.mean([z(w) for w in S])
null1=[ml(even(len(T))) for _ in range(N)]
p1=two(ml(T),null1); say(f'\n1 LENGTH: mean {ml(T):.2f}, median {np.median([len(w) for w in T])}; even draws {q(null1)}, median {np.median([len(w) for w in HUN])}; p {p1:.4f} {v(p1)}')
n2=[draw([len(w) for w in T]) for _ in range(N)]; null2=[mz(S) for S in n2]
p2=two(mz(T),null2); say(f'2 FREQUENCY: mean Zipf {mz(T):.2f}; entries of the same lengths {q(null2)}, median {np.median([z(w) for S in n2[:500] for w in S]):.2f}; p {p2:.4f} {v(p2)}')
null6=[chi(S) for S in n2]; p6=up(chi(T),null6); say(f'6 FIRST LETTER: distance {chi(T):.1f}; same lengths {q(null6)}; p {p6:.4f} {v(p6)}; letters',dict(Counter(w[0] for w in T).most_common()))
# ---- 3
U=[w for w in NOT if len(w)>=4]
inside=lambda s: s in TEXT      # s is never an entry itself, so a hit lies in a longer one
lets=Counter(''.join(HUN)); ks,ws=list(lets),list(lets.values())
nxt=defaultdict(Counter)
for w in HUN:
    s='^^'+w
    for i in range(2,len(s)): nxt[s[i-2:i]][s[i]]+=1
nx={k:(list(c),list(c.values())) for k,c in nxt.items()}
def chain(l):
    while 1:
        s='^^'
        while len(s)<l+2 and s[-2:] in nx: s+=rnd.choices(*nx[s[-2:]])[0]
        s=s[2:]
        if len(s)==l and s not in H and s not in C: return s
def flat(l):
    while 1:
        s=''.join(rnd.choices(ks,ws,k=l))
        if s not in H and s not in C: return s
memo={}
def ins(s):
    if s not in memo: memo[s]=inside(s)
    return memo[s]
k3=sum(map(ins,U)); L3=[len(w) for w in U]
def pools(g,m=1500): return {l:[g(l) for _ in range(m)] for l in set(L3)}
PC,PF=pools(chain),pools(flat); null3=[sum(ins(rnd.choice(PC[l])) for l in L3) for _ in range(N)]; f3=[sum(ins(rnd.choice(PF[l])) for l in L3) for _ in range(N)]
p3=up(k3,null3); say(f'3 PIECES: {k3} of {len(U)} stand inside a longer entry; word-like strings {q(null3)}; plain letters {q(f3)}; p {p3:.4f} {v(p3)}')
for s in U: say('    ',s,len(s),':',', '.join(re.findall('.*'+s+'.*',TEXT)[:5]) or 'in no entry')
# ---- 4, 5, 8
days=defaultdict(list)
for w,d in FIRST: days[d].append(w)
def once(): o=[]; [o.extend(rnd.sample(days[d],len(days[d]))) for d in sorted(days)]; return o
rises=lambda o: sum(a<b for a,b in zip(o,o[1:])); jac=lambda a,b: len(set(a)&set(b))/len(set(a)|set(b)); near=lambda o: np.mean([jac(a,b) for a,b in zip(o,o[1:])])
NS=set(NOT); place=lambda o: np.mean([i for i,w in enumerate(o) if w in NS])
R=[once() for _ in range(200)]; base=[w for w,_ in FIRST]; sh=[rnd.sample(base,len(base)) for _ in range(N)]
r4,r5,r8=(np.mean([f(o) for o in R]) for f in (rises,near,place)); n4,n5,n8=([f(o) for o in sh] for f in (rises,near,place))
p4,p5,p8=two(r4,n4),up(r5,n5),two(r8,n8)
say(f'4 ALPHABET: {r4:.1f} rises among {len(base)-1} neighbours; shuffled {q(n4)}; p {p4:.4f} {v(p4)}')
say(f'5 LETTERS: neighbours share {r5:.3f}; shuffled {np.mean(n5):.3f}, highest 5% from {np.percentile(n5,95):.3f}; p {p5:.4f} {v(p5)}')
say(f'8 TIME (not blind): titles in neither list, mean place {r8+1:.1f} of {len(base)}; shuffled {q(np.array(n8)+1)}; p {p8:.4f} {v(p8)}')
# ---- 7
names=set()
for f in ['../season15/names.txt','../season15/names_editor.txt']+sorted(glob.glob('../season15/ue4/names_*.txt')):
    for l in open(f,encoding='utf-8',errors='replace'):
        m=re.match(r'\s*\d+\s+\d+\s+(\S+)',l); names.update([m[1]] if m else l.split() if 'ue4' not in f else [])
PROG={x.lower() for n in names for x in re.findall('[A-Z]+(?![a-z])|[A-Z]?[a-z]+',n)}; PH=sorted(w for w in PROG if w in H and len(w)>2)
T7=[w for w in T if len(w)>2]; say(f'\nPROG: {len(names)} names, {len(PROG)} words, {len(PH)} of them in HUN')
def peers(w): return [x for x in bylen[len(w)] if abs(Z[x]-z(w))<=.25]
pp={}
def rate(w):
    if w not in pp: pp[w]=np.mean([x in PROG for x in peers(w)])
    return pp[w]
def null7(S,n): return sum(rng.random(n)<rate(w) for w in S)
s7=[w for w in T7 if w in PROG]; n7=null7(T7,N); p7=up(len(s7),n7); say(f'7 PROGRAM: {len(s7)} of {len(T7)}: {" ".join(s7)}; peers {q(n7)}; p {p7:.4f} {v(p7)}')
say('\nPASSED:',[n for n,p in zip('LENGTH FREQUENCY PIECES ALPHABET LETTERS FIRST PROGRAM TIME'.split(),(p1,p2,p3,p4,p5,p6,p7,p8)) if p<MARK],'| mark',MARK)
# ---- which common words
say('\nMOST FREQUENT K entries of HUN: median Zipf of',len(T),'even draws; titles',np.median([z(w) for w in T]))
rank=sorted(HUN,key=lambda w:-Z[w])
for K in (1000,3000,10000,30000,len(HUN)):
    a=[np.median([Z[w] for w in rnd.sample(rank[:K],len(T))]) for _ in range(2000)]; m=np.median([z(w) for w in T]); say(f'  K {K}: {q(a)} ->','fits' if np.percentile(a,2.5)<=m<=np.percentile(a,97.5) else 'does not fit')
# ---- controls
say('\nCONTROLS, 300 trials: share under the mark'); M=300
n=len(T); top=rank[:3000]
def frac(f): return f'{100*np.mean([f() for _ in range(M)]):.0f}%'
sub=null2[:2000]
def t2(S): a=[mz(draw([len(w) for w in S])) for _ in range(400)]; m,s=np.mean(a),np.std(a); return abs(mz(S)-m)/s>2.73      # normal form of the mark, two-sided
def t6(S): return up(chi(S),null6)<MARK
say('  1 plant common words',frac(lambda:two(ml(rnd.sample(top,n)),null1)<MARK),'| false',frac(lambda:two(ml(even(n)),null1)<MARK))
say('  2 plant common words',frac(lambda:t2(rnd.sample(top,n))),'| false',frac(lambda:t2(even(n))))
say('  6 plant common words',frac(lambda:t6(rnd.sample(top,n))),'| false',frac(lambda:t6(draw([len(w) for w in T]))))
def piece(l):
    while 1:
        w=rnd.choice(HUN)
        if len(w)>l:
            i=rnd.randrange(len(w)-l+1); s=w[i:i+l]
            if s not in H and s not in C: return s
say('  3 plant pieces of words',frac(lambda:up(sum(ins(piece(l)) for l in L3),null3)<MARK),'| false',frac(lambda:up(sum(ins(rnd.choice(PC[l])) for l in L3),null3)<MARK),'| all of the titles inside would give p',f'{up(len(U),null3):.4f}')
def half():
    o=rnd.sample(base,len(base)); i=sorted(rnd.sample(range(len(o)),len(o)//2)); 
    for j,w in zip(i,sorted(o[k] for k in i)): o[j]=w
    return o
def linked():
    o=rnd.sample(base,len(base))
    for i in range(1,len(o),2):
        a=[c for c in dict.fromkeys(o[i-1])]; k=rnd.sample(a,min(3,len(a))); w=list(o[i]); 
        for j,c in zip(rnd.sample(range(len(w)),min(len(k),len(w))),k): w[j]=c
        o[i]=''.join(w)
    return o
say('  4 plant half in order',frac(lambda:two(rises(half()),n4)<MARK),'| false',frac(lambda:two(rises(rnd.sample(base,len(base))),n4)<MARK))
say('  5 plant every second title takes 3 letters',frac(lambda:up(near(linked()),n5)<MARK),'| false',frac(lambda:up(near(rnd.sample(base,len(base))),n5)<MARK))
def t7(S): a=null7(S,2000); return up(sum(w in PROG for w in S),a)<MARK
def mixed(): k=len(T7)//4; return rnd.sample(PH,k)+rnd.sample(T7,len(T7)-k)
say('  7 plant a quarter from PROG',frac(lambda:t7(mixed())),'| false',frac(lambda:t7([rnd.choice(peers(w)) for w in T7])))
open('words_test.txt','w').write('\n'.join(out)+'\n')
