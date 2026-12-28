"""Question 1: every run of 3, 4 and 5 words of the poem in all books, against human texts and planted cut-ups."""
import sys,os,json,random; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from collections import defaultdict,Counter
from texts import *
from generate import TRAIN,TEST,ALLB
B={}
for d in sorted(os.listdir(BOOKS)):
    if d.isdigit(): B[int(d)]=toks(re.sub(r'\[?\b\d+\b\]?',' ',raw(int(d))))
for k,t in held().items():
    if 'gettysburg' not in k: B['h'+k]=toks(t)
print('books',len(B),'words',sum(map(len,B.values())))
rnd=random.Random(5); human={}
for g in('HV','HF','HA'):
    human[g]=[(ALLB[k],e) for k in TRAIN[g]+TEST[g] for e in excerpts(ALLB[k],8,3)]; rnd.shuffle(human[g])
def cutup(ids):
    out=[];n=0; ids=ids[:]; rnd.shuffle(ids)
    while n<133:
        for i in ids:
            l=rnd.choice(LN[i]); out.append(l); n+=len(l)
            if n>=133: break
    return cut(out)
LN={}
src=[k for k in B if isinstance(k,int) and k!=STEIN and k not in REFPROSE]
for i in src: LN[i]=[l for p in poems(i) for l in (toks(x) for x in p) if 5<=len(l)<=10]
outside=list(HF.values())[:4]+[1280,1612,10596,45674]      # taken out of the look-up for the second kind of cut-up
texts=[('POEM',set(),[toks(x) for x in POEM]),('LONG',set(),[toks(x) for x in LONG])]
for g in human: texts+=[(g,{n},e) for n,e in human[g][:44]]
texts+=[('CUT here',set(),cutup(src)) for _ in range(20)]+[('CUT away',set(outside),cutup(outside)) for _ in range(20)]
want={n:defaultdict(Counter) for n in(3,4,5,8)}
for _,_,L in texts:
    q=[w for l in L for w in l]
    for n in want:
        for i in range(len(q)-n+1): want[n][tuple(q[i:i+n])]
for b,s in B.items():
    for n in want:
        w=want[n]
        for x in zip(*[s[i:] for i in range(n)]):
            if x in w: w[x][b]+=1
def runs(L,n,inside=False):
    if inside: return [tuple(l[i:i+n]) for l in L for i in range(len(l)-n+1)]
    q=[w for l in L for w in l]; return [tuple(q[i:i+n]) for i in range(len(q)-n+1)]
def cnt(x,ex): return sum(k for b,k in want[len(x)][x].items() if b not in ex)
res=defaultdict(list); dropped=Counter()
for g,ex,L in texts:
    if g in human and any(cnt(x,ex) for x in runs(L,8)): dropped[g]+=1; continue
    if g in human and len(res[g])==40: continue
    r=[]
    for n in(3,4,5):
        c=[cnt(x,ex) for x in runs(L,n)]; r+=[100*np.mean(np.array(c)==0),100*np.mean(np.array(c)>=10)]
    c=[cnt(x,ex) for x in runs(L,5,True)]; r.append(100*np.mean(np.array(c)>0)); res[g].append(r)
print('dropped as reprints',dict(dropped))
print('per cent of runs: 3 words nowhere, 3 common, 4 nowhere, 4 common, 5 nowhere, 5 common, 5 inside a line found. Median [middle 90%]')
for g in res:
    a=np.array(res[g]); print(f'{g:9s}{len(a):3d}  '+'  '.join(f'{np.median(a[:,j]):.0f} [{np.percentile(a[:,j],5):.0f}, {np.percentile(a[:,j],95):.0f}]' for j in range(7)))
P=[toks(x) for x in POEM]
for n in(3,4,5): print('POEM',n,'runs',len(runs(P,n)),'nowhere',sum(cnt(x,())==0 for x in runs(P,n)),'common',sum(cnt(x,())>=10 for x in runs(P,n)))
for n in(3,4,5): print('POEM found,',n,'words:',', '.join(f"{' '.join(x)} ({cnt(x,())})" for x in runs(P,n) if cnt(x,())))
