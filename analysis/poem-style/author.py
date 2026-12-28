"""Question 4: verse of 133 words against prose of 2,150 words, eight writers; then POEM against ANSWERS; then shared words."""
import sys,os,json,random,glob; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from collections import Counter
from texts import *
from reference import FUNC
rnd=random.Random(3); K=2150
def chunks(q,k,m): s=list(range(0,len(q)-k,k)); rnd.shuffle(s); return [q[i:i+k] for i in s[:m]]
W=list(PAIRS); verse={w:[[x for l in e for x in l] for e in excerpts(PAIRS[w][0],15,9)] for w in W}
prose={w:chunks([x for p in paras(PAIRS[w][1])[60:] for x in toks(' '.join(p))],K,15) for w in W}
A=toks(open('../answers-page/walk/text-from-image.txt',encoding='utf-8').read()); P=[w for l in POEM for w in toks(l)]
allp=[c for w in W for c in prose[w]]; top=[w for w,_ in Counter(x for c in allp for x in c).most_common(150)]
def fv(q): c=Counter(q); return np.array([c[w]/len(q) for w in top])
Mx=np.array([fv(c) for c in allp]); mu,sd=Mx.mean(0),Mx.std(0)+1e-9
def gram(q): s=' '.join(q); return Counter(s[i:i+4] for i in range(len(s)-3))
gt=Counter()
for c in allp: gt.update(sorted(set(gram(c))))
G=[g for g,k in gt.most_common(3000)]; gi={g:i for i,g in enumerate(G)}
def gv(q):
    v=np.zeros(len(G))
    for g,k in gram(q).items():
        if g in gi: v[gi[g]]=k
    return np.log1p(v)
gm=np.mean([gv(c)/np.linalg.norm(gv(c)) for c in allp],0)
def vec(q): z=(fv(q)-mu)/sd; g=gv(q); g=g/np.linalg.norm(g)-gm; return z/np.linalg.norm(z),g/np.linalg.norm(g)
PV={w:[vec(c) for c in prose[w]] for w in W}; VV={w:[vec(c) for c in verse[w]] for w in W}; a=vec(A); p=vec(P)
def cos(x,y,j): return x[j]@y[j]
for j,n in((0,'function words'),(1,'letter 4-grams')):
    S={(v,q):[cos(x,y,j) for x in VV[v] for y in PV[q]] for v in W for q in W}
    e=[]
    for h in W:      # writer h left out when the threshold is set
        same=np.array([s for (v,q),l in S.items() if v==q!=h for s in l]); diff=np.array([s for (v,q),l in S.items() if v!=q and h not in(v,q) for s in l])
        th=min(np.concatenate([same,diff])[::7],key=lambda t:abs(np.mean(same<t)-np.mean(diff>=t)))
        e.append((np.mean(np.array(S[h,h])<th),np.mean([s>=th for q in W if q!=h for s in S[h,q]])))
    same=np.array([s for (v,q),l in S.items() if v==q for s in l]); diff=np.array([s for (v,q),l in S.items() if v!=q for s in l]); auc=np.mean(same[:,None]>diff[None,::11])
    first=np.mean([np.mean([w==max(W,key=lambda q:np.mean([cos(x,y,j) for y in PV[q]])) for x in VV[w]]) for w in W])
    print(f'{n}: same writer missed {100*np.mean([x[0] for x in e]):.0f}%, other writer accepted {100*np.mean([x[1] for x in e]):.0f}% (by writer {min(sum(x)/2 for x in e)*100:.0f} to {max(sum(x)/2 for x in e)*100:.0f}%), area {auc:.2f}, right writer first of eight {100*first:.0f}% (chance 12.5)')
    print(f'   POEM with ANSWERS {cos(p,a,j):+.3f}; median same {np.median(same):+.3f}, different {np.median(diff):+.3f}; share of different pairs above POEM-ANSWERS {100*np.mean(diff>cos(p,a,j)):.0f}%, of same pairs {100*np.mean(same>cos(p,a,j)):.0f}%')

# shared words
def stem(w):
    w=w.split("'")[0]
    for s in('ations','ation','ating','ated','ates','ate','ings','ing','ions','ion','ened','ies','ed','es','ly','s','e','y'):
        if w.endswith(s) and len(w)-len(s)>=3: return w[:-len(s)]
    return w
def st(q): return {stem(w) for w in q if w not in FUNC and len(w)>2}
from generate import TRAIN,TEST,ALLB
sa,sp=st(A),st(P); print('\nstems in POEM',len(sp),'in ANSWERS',len(sa),'shared',len(sp&sa),sorted(sp&sa))
def shares(X,Y): return len(X&Y)/len(X)
hs={g:[shares(st([x for l in e for x in l]),sa) for k in TRAIN[g]+TEST[g] for e in excerpts(ALLB[k],8,3)] for g in('HV','HF','HA')}
for g in hs: print(f'   {g} {len(hs[g])} texts: share of their stems in ANSWERS median {100*np.median(hs[g]):.0f}%, 95th {100*np.percentile(hs[g],95):.0f}%, at or above POEM ({100*shares(sp,sa):.0f}%) {100*np.mean(np.array(hs[g])>=shares(sp,sa)):.0f}%')
cw=[]
for f in sorted(glob.glob('../../sources/community-wiki/docs/*.md')):
    if 'ANSWERS' in f or 'AMA' in f: continue
    t=re.sub(r'https?:\S+|\]\([^)]*\)|<[^>]*>|`[^`]*`',' ',open(f,encoding='utf-8',errors='replace').read()); cw+=toks(t)
ch=[cw[i:i+K] for i in range(0,len(cw)-K,K)]; x=np.array([shares(sp,st(c)) for c in ch]); print(f'   POEM with {len(ch)} pieces of the community wiki: median {100*np.median(x):.0f}%, highest {100*x.max():.0f}%, at or above ANSWERS {100*np.mean(x>=shares(sp,sa)):.0f}%')
g=[vec(c) for c in ch]; print('   ADDED: POEM with the community wiki,',', '.join(f'{n} median {np.median([cos(p,y,j) for y in g]):+.3f}, highest {max(cos(p,y,j) for y in g):+.3f} (ANSWERS {cos(p,a,j):+.3f})' for j,n in((0,'function words'),(1,'letter 4-grams'))))
op=[c for c in allp]; x=np.array([shares(sp,st(c)) for c in op]); print(f'   POEM with {len(op)} pieces of old prose: median {100*np.median(x):.0f}%, at or above ANSWERS {100*np.mean(x>=shares(sp,sa)):.0f}%')
T={os.path.basename(f)[:-3].lower() for f in glob.glob('../../sources/community-wiki/docs/*.md')}; T={t for t in T if t.isalpha() and os.path.exists(f'../../sources/community-wiki/docs/{t.upper()}.md') and t not in FUNC and len(t)>2 and t not in('answers','index','readme','home')}
ts=lambda q:{w for w in q if w in T}
h=[len(ts([x for l in e for x in l])) for g in hs for k in TRAIN[g]+TEST[g] for e in excerpts(ALLB[k],8,3)]
print('one-word titles in capitals',len(T),'POEM contains',sorted(ts(P)),'; human texts with as many or more',f'{100*np.mean(np.array(h)>=len(ts(P))):.0f}%, median {np.median(h):.0f}')
