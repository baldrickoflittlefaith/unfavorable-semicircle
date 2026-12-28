"""Question 5: 18 forms of verse and hidden order against 10,000 shuffles, with planted cases."""
import sys,os,random,subprocess; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from measure import *
HAND=[7,7,7,14,7,11,13,11,10,10,10,8,11,12,9,11,10,7,10]; ROUNDS=10000
def say(ws):
    o=subprocess.run(['espeak-ng','-q','--ipa','-v','en-us'],input='\n\n'.join(ws)+'\n',capture_output=True,text=True).stdout.split('\n'); o=[x.strip() for x in o if x.strip()]
    assert len(o)==len(ws),(len(o),len(ws)); return dict(zip(ws,o))
VO='aeiouæɑɒɔəɚɛɜɪʊʌᵻɐ'; PH={}
def syl(w): return re.findall('['+VO+']+[ːɹ]?',PH[w].replace('ˈ','').replace('ˌ','')) 
def rhyme(w):
    s=PH[w]; i=s.rfind('ˈ'); s=s[i:] if i>=0 else s; m=re.search('['+VO+'].*',s); return m.group().replace('ˌ','') if m else s
def stress(w):
    n=max(1,len(syl(w))); 
    if w in FUNC: return [0]*n
    out=[];
    for m in re.finditer("([ˈˌ]?)[^"+VO+"ˈˌ]*["+VO+"]+",PH[w]): out.append(int(m.group(1)=='ˈ'))
    return out or [1]
WL={w for w in WORDS if len(w)>=4 and c1[w]>=3}
def longest(s): return max([j-i for i in range(len(s)) for j in range(i+4,len(s)+1) if s[i:j] in WL] or [0])
def tri(q): return np.mean([np.log2(p3(q[i-2],q[i-1],q[i])) for i in range(2,len(q))])
def forms(L):
    s=[sum(len(syl(w)) for w in l) for l in L]; n=[len(l) for l in L]; r=[rhyme(l[-1]) for l in L]; v=[syl(l[-1])[-1] if syl(l[-1]) else '' for l in L]; m=len(L)
    same=lambda i,j: r[i]==r[j]; nr=lambda i,j: v[i]==v[j]
    f=[-np.mean([abs(s[i]-s[i+1]) for i in range(0,m-1,2)]),-np.mean([abs(s[i]-s[i+1]) for i in range(1,m-1,2)]),-np.mean([abs(n[i]-n[i+1]) for i in range(0,m-1,2)]),
       sum(same(i,i+1) for i in range(0,m-1,2)),sum(same(i,i+2) for i in range(m-2)),sum(same(i,i+3) for i in range(m-3)),sum(nr(i,j) for i in range(m) for j in range(i+1,min(m,i+4)))]
    a=''.join(l[0][0] for l in L); z=''.join(l[-1][-1] for l in L); d=''.join((''.join(l)+' '*30)[i] for i,l in enumerate(L)).strip()
    return f+[longest(a),longest(a[::-1]),longest(z),longest(z[::-1]),longest(d),tri([l[0] for l in L]),tri([l[-1] for l in L])]
FN='1 syllables in pairs|2 syllables in pairs from line 2|3 words in pairs|4 rhyme AABB|5 rhyme at distance 2|6 rhyme at distance 3|7 near rhyme within 3 lines|11 first letters down|12 first letters up|13 last letters down|14 last letters up|15 diagonal|16 first words as text|17 last words as text'.split('|')
def alt(L): b=[x for l in L for x in sum((stress(w) for w in l),[])]; return np.mean([x!=y for x,y in zip(b,b[1:])])
def run(name,L,full=True):
    global PH
    PH.update(say(sorted({w for l in L for w in l}-set(PH)))); rnd=random.Random(1); o=forms(L); c=np.zeros(len(o))
    for _ in range(ROUNDS):
        X=L[:]; rnd.shuffle(X); c+=np.array(forms(X))>=np.array(o)-1e-9
    print(f'\n{name}'); 
    for n,x,k in zip(FN,o,c): print(f'   {n:38s} {x:7.2f}  p {(k+1)/(ROUNDS+1):.4f}')
    q=[w for l in L for w in l]; lens=[len(l) for l in L]; S=[len(syl(w)) for w in q]
    def cutsd(b): b=[0]+sorted(b)+[len(q)]; return np.std([sum(S[i:j]) for i,j in zip(b,b[1:])])
    o8=cutsd(list(np.cumsum(lens)[:-1])); k=sum(cutsd(rnd.sample(range(1,len(q)),len(L)-1))<=o8 for _ in range(ROUNDS)); print(f'   {"8 one syllable count (spread)":38s} {o8:7.2f}  p {(k+1)/(ROUNDS+1):.4f}')
    o9=alt(L); k=0
    for _ in range(ROUNDS): k+=alt([rnd.sample(l,len(l)) for l in L])>=o9
    print(f'   {"9 stress alternates":38s} {o9:7.2f}  p {(k+1)/(ROUNDS+1):.4f}')
    C=[w for w in q if w not in FUNC]; o10=allit(L); cl_=[sum(w not in FUNC for w in l) for l in L]; k=0
    for _ in range(ROUNDS):
        z=rnd.sample(C,len(C)); i=0; X=[]
        for n in cl_: X.append(z[i:i+n]); i+=n
        k+=allit(X)>=o10
    print(f'   {"10 alliteration of neighbours":38s} {o10:7.2f}  p {(k+1)/(ROUNDS+1):.4f}')
    print('   18 villanelle: lines that come back word for word:',sum(L.count(l)>1 for l in L),'of',len(L))
P=[toks(x) for x in POEM]; Q=[toks(x) for x in LONG]
PH.update(say(sorted({w for l in P+Q for w in l}))); m=[sum(len(syl(w)) for w in l) for l in P]
print('syllables by program',m); print('syllables by hand   ',HAND,'different in lines',[i+1 for i,(a,b) in enumerate(zip(m,HAND)) if a!=b])
print('end words',[(l[-1],rhyme(l[-1])) for l in P]); print('first letters',''.join(l[0][0] for l in P),' last letters',''.join(l[-1][-1] for l in P),' words',[len(l) for l in P])
print('alliterating neighbours:',[(x,y) for l in P for q in [[w for w in l if w not in FUNC]] for x,y in zip(q,q[1:]) if sound(x)==sound(y)!='V'])
run('POEM',P); run('LONG',Q)

blake="""the time you won your town the race
we chaired you through the market place
man and boy stood cheering by
and home we brought you shoulder high
to day the road all runners come
shoulder high we bring you home
and set you at your threshold down
townsman of a stiller town
smart lad to slip betimes away
from fields where glory does not stay
and early though the laurel grows
it withers quicker than the rose
eyes the shady night has shut
cannot see the record cut
and silence sounds no worse than cheers
after earth has stopped the ears
now you will not swell the rout
of lads that wore their honours out""".split('\n')
run('PLANTED pairs (Housman, 18 lines)',[x.split() for x in blake])
ac=[list(l) for l in P]
for l,c in zip(ac[5:11],'hidden'): l[0]=next(w for w in sorted(WL) if w[0]==c)
run('PLANTED acrostic HIDDEN in lines 6 to 11',ac)
# added after looking: three neighbours with one syllable count
rnd=random.Random(2); t=lambda s: sum(s[i]==s[i+1]==s[i+2] for i in range(len(s)-2)); k=sum(t(rnd.sample(HAND,19))>=t(HAND) for _ in range(ROUNDS)); print('\nADDED AFTER LOOKING, 19: runs of three lines with one syllable count, by hand:',t(HAND),'p',(k+1)/(ROUNDS+1))

import json
D=json.load(open(f'{OUT}/texts.json')); print('\nADDED AFTER LOOKING: controls for forms 8 and 9, 20 unseen texts a class, 200 shuffles')
for k in('HV','HF','HA','M1','M2','M3','T'):
    X=D['test'][k]; PH.update(say(sorted({w for L in X for l in L for w in l}-set(PH)))); a8=0; al=[]; a9=0
    for L in X:
        q=[w for l in L for w in l]; S=[len(syl(w)) for w in q]; cs=lambda b: np.std([sum(S[i:j]) for i,j in zip([0]+sorted(b),sorted(b)+[len(q)])]); o=cs(list(np.cumsum([len(l) for l in L])[:-1])); a8+=np.mean([cs(rnd.sample(range(1,len(q)),len(L)-1))<=o for _ in range(200)])<.0028
        v=alt(L); al.append(v); a9+=np.mean([alt([rnd.sample(l,len(l)) for l in L])>=v for _ in range(200)])<.0028
    print(f'   {k:3s} pass form 8: {a8} of 20; stress alternates, median {np.median(al):.2f} [{min(al):.2f}, {max(al):.2f}], pass form 9: {a9} of 20')
