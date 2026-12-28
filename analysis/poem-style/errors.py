"""Question 3: doubled words, a/an slips and nonwords in the generated texts, in human texts and in ANSWERS."""
import sys,os,json; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from measure import *
def dist(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a):
        p,d[0]=d[0],i+1
        for j,y in enumerate(b): p,d[j+1]=d[j+1],min(d[j+1]+1,d[j]+1,p+(x!=y))
    return d[-1]
COMMON=[w for w,k in c1.items() if k>=10 and len(w)>=5]
def near(w): return next((c for c in COMMON if abs(len(c)-len(w))<3 and c[0]==w[0] and dist(w,c)<=(2 if len(w)>=7 else 1)),None) if len(w)>=5 else None
D=json.load(open(f'{OUT}/texts.json')); tr={w for ids in(GENA,GENB) for n in ids for p in poems(n) for x in p for w in toks(x)}
print('class, texts, per 133 words: doubled | a before a vowel or an before a consonant | right "an" | nonwords not in the training verse | of these near a common word | texts with a doubled word, with an a/an slip, with 1 to 3 nonwords, with all three signs')
print('texts of the letter network by number of nonwords 0,1,2,...:',[sum(len([w for w in nonwords(t) if w not in tr])==i for t in D['train']['C']+D['test']['C']) for i in range(12)])
E={}
for k in 'HV HF HA M1 M2 M3 C T'.split():
    T=D['train'][k]+D['test'][k]; a=[slips(t) for t in T]; nw=[[w for w in nonwords(t) if w not in tr] if k[0]!='H' else nonwords(t) for t in T]; n=len(T)
    an=sum(x=='an' for t in T for l in t for x in l); ne=[w for x in nw for w in x]; m=[(w,near(w)) for w in set(ne)]; mm={w for w,c in m if c}
    print(f"{k:3s}{n:4d}  {sum(x[0] for x in a)/n:.2f} | {sum(x[1] for x in a)/n:.2f} | {an/n:.2f} | {len(ne)/n:.2f} | {sum(w in mm for w in ne)/n:.2f} | {100*sum(x[0]>0 for x in a)/n:.0f}% {100*sum(x[1]>0 for x in a)/n:.0f}% {100*sum(0<len(x)<4 for x in nw)/n:.0f}% {100*sum(x[0]>0 and x[1]>0 and 0<len(y)<4 for x,y in zip(a,nw))/n:.0f}%")
    print('     nonwords, examples:',', '.join(ne[:14]))
p=D['probe']['POEM'][0]; print('POEM',slips(p),nonwords(p),[near(w) for w in nonwords(p)],'right "an":',sum(w=='an' for l in p for w in l),'; in the verse of A or B:','tommorow' in tr)

from generate import stream
q=stream(GENA+GENB); print('doubled words in the training verse',sum(a==b and a not in('\n','\n\n') for a,b in zip(q,q[1:])),'"the the"',sum(a==b=='the' for a,b in zip(q,q[1:])),'"a answer"',sum(a=='a' and b=='answer' for a,b in zip(q,q[1:])),'of words',len(q))
for w in 'AB':
    for temp,X in json.load(open(f'{OUT}/net_{w}.json')).items():
        z=[x for t in X for l in t.split('\n')[1:-1] for x in [toks(l)]]; n=sum(map(len,z)); pr=[p for l in z for p in zip(l,l[1:])]
        print(f"letter network {w}, temperature {temp}: words {n}, nonwords not in the training verse {133*len([x for x in nonwords(z) if x not in tr])/n:.1f} per 133; 'the the' {pr.count(('the','the'))}; before a vowel: a {sum(a=='a' and bool(VOW.match(b)) for a,b in pr)}, an {sum(a=='an' and bool(VOW.match(b)) for a,b in pr)}")
for k in ('T','M1','M2','M3','HV','HF','HA'):
    pr=[p for t in D['train'][k]+D['test'][k] for l in t for p in zip(l,l[1:])]; print(f"{k}: 'the the' {pr.count(('the','the'))}; before a vowel: a {sum(a=='a' and bool(VOW.match(b)) for a,b in pr)}, an {sum(a=='an' and bool(VOW.match(b)) for a,b in pr)}")
print('ANSWERS, doubled words:');t=open('../answers-page/walk/text-from-image.txt',encoding='utf-8').read(); L=[toks(x) for x in t.split('\n') if toks(x)]; n=sum(map(len,L))
print('ANSWERS words',n,'doubled, a/an',slips(L),'nonwords',sorted(set(nonwords(L))))
q=toks(t); print([(' '.join(q[max(0,i-3):i+4])) for i in range(len(q)-1) if q[i]==q[i+1]],'a before a vowel or an before a consonant 0; right an',sum(a=='an' and bool(VOW.match(b)) for a,b in zip(q,q[1:])))
