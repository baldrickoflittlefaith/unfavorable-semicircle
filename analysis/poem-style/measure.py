"""The 16 measures, their spread in each class, and the procedure human/generated with its error rate. Reads OUT/ref.pkl and OUT/texts.json."""
import sys,os,json,pickle,random,re; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from texts import *
from reference import FUNC
R=pickle.load(open(f'{OUT}/ref.pkl','rb')); c1,c2,c3,k3,cl,ix,sem=(R[k] for k in('c1','c2','c3','k3','cl','ix','sem'))
N=sum(c1.values()); V=len(c1); from collections import Counter
f1,f2=Counter(),Counter()
for a,b in c2: f1[a]+=1
for a,b,c in c3: f2[a,b]+=1
n1,n2=Counter(),Counter()
for (a,b),k in c2.items(): n1[a]+=k
for (a,b,c),k in c3.items(): n2[a,b]+=k
WORDS={w.strip().lower() for w in open(os.environ.get('POEM_WORDS','../layout/kept/words.txt'),encoding='utf-8')}
def p1(w): return (c1[w]+V/(N+V))/(N+V)
def p2(a,w): n=n1[a]; t=f1[a]; return (c2[a,w]+t*p1(w))/(n+t) if n+t else p1(w)
def p3(a,b,w): n=n2[a,b]; t=f2[a,b]; return (c3[a,b,w]+t*p2(b,w))/(n+t) if n+t else p2(b,w)
def cls(w):
    if w in FUNC: return w
    if w in cl: return cl[w]
    for s in ('ing','ed','ly','ness','tion','ous','ful','less','est','er','s'):
        if w.endswith(s): return '?'+s
    return '?'
VOW=re.compile(r'^(?!uni|eu|use|usu|one$|once|ut)[aeiou]|^hour|^honou?r|^honest|^heir')
def sound(w):
    for a,b in (('kn','n'),('wr','r'),('ph','f'),('wh','w'),('qu','k'),('sh','sh'),('ch','ch'),('th','th')):
        if w.startswith(a): return b
    if w[0]=='c': return 's' if w[1:2] in tuple('eiy') else 'k'
    if VOW.match(w): return 'V'
    return w[0]
def allit(L):
    a=[(sound(x),sound(y)) for l in L for q in [[w for w in l if w not in FUNC]] for x,y in zip(q,q[1:])]
    return np.mean([x==y and x!='V' for x,y in a]) if a else 0
def lcs(a,b):
    p=[0]*(len(b)+1)
    for x in a:
        q=[0]
        for j,y in enumerate(b): q.append(p[j]+1 if x==y else max(p[j+1],q[j]))
        p=q
    return p[-1]
NAMES='new2 new3 nonword slips newclass lp lpworst cohline cohtext reuse func lenmean lensd allit frames endfunc'.split()
def slips(L):
    q=[w for l in L for w in l]; d=sum(a==b for l in L for a,b in zip(l,l[1:])); v=0
    for a,b in zip(q,q[1:]):
        if a=='a' and VOW.match(b): v+=1
        if a=='an' and not VOW.match(b) and b[0]!='h': v+=1
    return d,v
def known(w):
    w=re.sub(r"'(s|d|ll|t|re|ve|st)$",'',w)
    if w in WORDS or c1[w]>=2: return True
    for s in ('s','es','ed','d','ing','er','r','est','st','ly','eth','ies','ied','n'):
        if w.endswith(s) and len(w)-len(s)>=2:
            b=w[:-len(s)]
            if b in WORDS or b+'e' in WORDS or (s in('ies','ied') and b+'y' in WORDS) or (len(b)>2 and b[-1]==b[-2] and b[:-1] in WORDS): return True
    return False
def nonwords(L): return [w for l in L for w in l if not known(w)]
def skel(L): 
    s=[' '.join(w if w in FUNC else 'X' for w in l) for l in L[:-1] if len(l)>3]; return sum(s[i]==s[j] for i in range(len(s)) for j in range(i))
def measures(L,rnd):
    q=[w for l in L for w in l]; b=[x for l in L for x in zip(l,l[1:])]; t=[x for l in L for x in zip(l,l[1:],l[2:])]
    kt=[x for l in L for k in [[cls(w) for w in l]] for x in zip(k,k[1:],k[2:])]
    lp=[]
    for l in L:
        for i,w in enumerate(l): lp.append(np.log2(p3(l[i-2],l[i-1],w) if i>1 else p2(l[0],w) if i==1 else p1(w)))
    C=[[(i,w) for i,w in enumerate(l) if w not in FUNC] for l in L]
    far=[sem[ix[a]]@sem[ix[z]] for l in C for i,a in l for j,z in l if j-i>=3 and a in ix and z in ix and a!=z]
    ws=[ix[w] for l in C for _,w in l if w in ix]; M=sem[ws]; G=M@M.T; u=np.triu_indices(len(ws),1); keep=np.array([ws[i]!=ws[j] for i,j in zip(*u)]); allp=G[u][keep].mean()
    cw=[w for l in C for _,w in l]; o=allit(L); sh=[]
    lens=[len(l) for l in C]
    for _ in range(200):
        z=cw[:]; rnd.shuffle(z); k=0; X=[]
        for n in lens: X.append(z[k:k+n]); k+=n
        sh.append(allit(X))
    sk=[[w if w in FUNC else 'X' for w in l] for l in L]
    fr=np.mean([2*lcs(sk[i],sk[j])/(len(sk[i])+len(sk[j])) for i in range(len(sk)) for j in range(i)])
    full=L[:-1]
    return [np.mean([x not in c2 for x in b]),np.mean([x not in c3 for x in t]),len(nonwords(L))/len(q),sum(slips(L)),np.mean([x not in k3 for x in kt]),np.mean(lp),np.mean(sorted(lp)[:len(lp)//10]),
      (np.mean(far) if far else allp)-allp,allp,1-len(set(cw))/len(cw),1-len(cw)/len(q),np.mean([len(l) for l in full]),np.std([len(l) for l in full]),o-np.mean(sh),fr,np.mean([l[-1] in FUNC for l in full])]
def main():
    from sklearn.linear_model import LogisticRegression
    from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
    from sklearn.preprocessing import StandardScaler
    rnd=random.Random(1); D=json.load(open(f'{OUT}/texts.json')); F={p:{k:np.array([measures(t,rnd) for t in D[p][k]]) for k in D[p]} for p in D}
    pickle.dump(F,open(f'{OUT}/features.pkl','wb'))
    H=['HV','HF','HA']; G=['M1','M2','M3','C','T']; po=F['probe']['POEM'][0]; lo=F['probe']['LONG'][0]
    print('SPREAD OF EACH MEASURE: median [middle 90%] in the unseen texts; in () the share of the class (all 80 texts) at or below POEM, in %')
    for i,n in enumerate(NAMES):
        print(f'\n{n}: POEM {po[i]:.3f}  LONG {lo[i]:.3f}')
        for k in H+G+['S','K']:
            x=F['test'][k][:,i] if k in F['test'] else F['probe'][k][:,i]; a=np.concatenate([F['train'][k][:,i],x]) if k in F['test'] else x
            print(f'   {k:3s} {np.median(x):7.3f} [{np.percentile(x,5):.3f}, {np.percentile(x,95):.3f}]  ({100*np.mean(a<=po[i]):.0f})')
    print('\nONE THRESHOLD, unseen texts: smallest share of texts put wrong, human (60) against each generator (20), the two sides weighted alike')
    hu=np.vstack([F['test'][k] for k in H])
    for i,n in enumerate(NAMES):
        o=[]
        for g in G:
            x=F['test'][g][:,i]; best=.5
            for th in np.concatenate([hu[:,i],x]):
                e=(np.mean(hu[:,i]>th)+np.mean(x<=th))/2; best=min(best,e,1-e)
            o.append(best)
        print(f'   {n:9s}'+' '.join(f'{g} {100*e:3.0f}%' for g,e in zip(G,o)))
    def fit(cols=None,name='all 16'):
        c=list(range(16)) if cols is None else cols
        X=np.vstack([F['train'][k][:,c] for k in H+G]); y=np.concatenate([[int(k in G)]*len(F['train'][k]) for k in H+G]); w=np.concatenate([[1/3/len(F['train'][k]) if k in H else 1/5/len(F['train'][k])]*len(F['train'][k]) for k in H+G]); w*=len(y)/2
        s=StandardScaler().fit(X); m=LogisticRegression(C=.3,max_iter=5000).fit(s.transform(X),y,sample_weight=w); l=LinearDiscriminantAnalysis(solver='lsqr',shrinkage='auto',priors=[.5,.5]).fit(s.transform(X),y)
        pr=lambda Z:(m.predict_proba(s.transform(Z[:,c]))[:,1],l.predict_proba(s.transform(Z[:,c]))[:,1])
        print(f'\nPROCEDURE, {name}: share called "generated" (logistic / linear), 20 unseen texts a class')
        for k in H+G: a,b=pr(F['test'][k]); print(f'   {k:3s} {100*np.mean(a>.5):3.0f}% / {100*np.mean(b>.5):3.0f}%   reaching 0.95 either way: {100*np.mean((a>.95)|(a<.05)):.0f}%')
        for a_ in (H,G):
            e=[np.mean([(np.array(pr(F['test'][k])[j])>.5)!=(k in G) for k in a_]) for j in(0,1)]; print('   wrong,','human' if a_ is H else 'generated',' / '.join(f'{100*x:.0f}%' for x in e))
        a,b=pr(F['probe']['S']); print(f'   S  called generated {100*np.mean(a>.5):.0f}% / {100*np.mean(b>.5):.0f}%')
        for nm,sl in (('K from M3',slice(0,10)),('K from C',slice(10,20))): a,b=pr(F['probe']['K'][sl]); print(f'   {nm}  called human {100*np.mean(a<.5):.0f}% / {100*np.mean(b<.5):.0f}%')
        for nm in('POEM','LONG'): a,b=pr(F['probe'][nm]); print(f'   {nm} probability of "generated": {a[0]:.3f} / {b[0]:.3f}')
        if cols is None:
            z=s.transform(po[None]); print('   largest pulls on POEM (positive = generated):',', '.join(f'{NAMES[i]} {v:+.2f}' for i,v in sorted(enumerate(m.coef_[0]*z[0]),key=lambda q:-abs(q[1]))[:8]))
            print('\nDISTANCE FROM EACH CLASS (covariance shrunk, from the 60 training texts): share of the unseen texts of the class that lie nearer than POEM')
            from sklearn.covariance import LedoitWolf
            for k in H+G:
                q=LedoitWolf().fit(s.transform(F['train'][k])); d=q.mahalanobis(s.transform(F['test'][k])); e=q.mahalanobis(z)[0]; print(f'   {k:3s} POEM {e**.5:5.1f}, unseen texts median {np.median(d)**.5:.1f}, nearer {100*np.mean(d<e):.0f}%')
    fit()
    fit([i for i,n in enumerate(NAMES) if n not in('nonword','slips')],'without nonword and slips')
    free=[i for i,n in enumerate(NAMES) if n in 'slips cohline cohtext reuse func lenmean lensd allit frames endfunc'.split()]
    fit(free,'only the ten measures without vocabulary (added after looking)')
    s=StandardScaler().fit(np.vstack([F['train'][k][:,free] for k in H+G])); print('\nDISTANCE with these ten')
    from sklearn.covariance import LedoitWolf
    for k in H+G:
        q=LedoitWolf().fit(s.transform(F['train'][k][:,free])); d=q.mahalanobis(s.transform(F['test'][k][:,free])); e=q.mahalanobis(s.transform(po[None,free]))[0]; print(f'   {k:3s} POEM {e**.5:5.1f}, nearer {100*np.mean(d<e):.0f}%')
    print('\nPAIRS OF LINES WITH ONE SKELETON (lines of 4 words or more), texts with none, median: POEM',skel(D['probe']['POEM'][0]))
    for k in H+G: v=[skel(t) for t in D['train'][k]+D['test'][k]]; print(f'   {k:3s} {100*np.mean(np.array(v)==0):.0f}%  {np.median(v):.0f}')
    print('\nPOEM: slips (doubled, a/an)',slips(D['probe']['POEM'][0]),'nonwords',nonwords(D['probe']['POEM'][0]))
if __name__=='__main__': main()
