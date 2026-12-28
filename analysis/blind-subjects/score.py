"""Stage 1: shares, agreement, gate.   PY -B score.py   (in analysis/blind-subjects; scipy)"""
import csv,re
from collections import Counter,defaultdict
from scipy.stats import fisher_exact,beta
T=lambda n:list(csv.DictReader(open(n),delimiter='\t'));K={(r['viewer'],r['id']):r for r in T('key.tsv')};J=T('judged.tsv')
conf={}
for v in '123':
    L={l[:2]:l.split(' | ') for l in open(f'answers/stage1-viewer{v}.txt').read().splitlines()}
    for (w,i),r in K.items():
        if w==v:m=re.search(r'(\d+)\s*$',L[r['number']][2]);conf[v,i]=int(m[1]) if m else 0
def share(k,n):return f"{k} of {n} ({100*k/max(n,1):.0f}%)"
def rate(sel):return share(sum(r['v'+v]=='R' for r in sel for v in '123'),3*len(sel))
known=[r for r in J if not r['id'].startswith('none')]
def agreed(r):
    c=Counter(r['name'+v] for v in '123' if r['name'+v]!='-');n,k=c.most_common(1)[0] if c else ('-',0);who=[v for v in '123' if r['name'+v]==n];return n,k,all(r['v'+v]=='R' for v in who),sum(conf[v,r['id']] for v in who)/3
if __name__=='__main__':
    kinds=list(dict.fromkeys(K['1',r['id']]['kind'] for r in known));kd=lambda r:K['1',r['id']]['kind'];rc=lambda r:K['1',r['id']]['recipe']
    print('FIRST GUESS RIGHT, all known pictures:',rate(known),'; without the town plan, which all three viewers perhaps recognised:',rate([r for r in known if r['id']!='cityplan']))
    print('right or near:',share(sum(r['v'+v] in 'RN' for r in known for v in '123'),120))
    for k in kinds:
        s=[r for r in known if kd(r)==k];g=[r for r in s if agreed(r)[1]>1];ok=sum(agreed(r)[2] for r in g);n=sum(r['v'+v]=='R' for r in s for v in '123');print(f"  {k}: {rate(s)}; agreed in {len(g)} of {len(s)}, agreed subject right in {ok}  (1) {'met' if n>=15 else 'NOT MET'}  (2, in the kind) {'met' if g and ok/len(g)>=.7 else 'NOT MET'}")
        for f in dict.fromkeys(rc(r) for r in s):print('     ',f,rate([r for r in s if rc(r)==f]))
    print('BY POSITION')
    for t in('as it is','mirrored','turned'):q=[(r,v) for r in known for v in '123' if K[v,r['id']]['turned'].startswith(t)];print('  ',t,share(sum(r['v'+v]=='R' for r,v in q),len(q)))
    A=[r for r in known if agreed(r)[1]>1];B=[r for r in known if agreed(r)[1]<2];a=sum(agreed(r)[2] for r in A);b=sum(any(r['v'+v]=='R' for v in '123') for r in B);bg=sum(r['v'+v]=='R' for r in B for v in '123')
    p=fisher_exact([[a,len(A)-a],[b,len(B)-b]])[1];print('AGREEMENT of 2 or 3: agreed subject right',share(a,len(A)),'; no agreement: first guesses right',share(bg,3*len(B)),', pictures with a right one',share(b,len(B)),f'; Fisher p {p:.4f}')
    for n in(3,2):
        s=[r for r in known if agreed(r)[1]==n];print('   agreement of',n,share(sum(agreed(r)[2] for r in s),len(s)))
    print('SHARED MISTAKES:',', '.join(f"{r['id']} = {agreed(r)[0]} ({agreed(r)[1]}, strength {agreed(r)[3]:.0f})" for r in A if not agreed(r)[2]))
    print('CONFIDENCE of a first guess')
    for lo,hi in((0,20),(20,40),(40,60),(60,90),(90,101)):q=[(r,v) for r in known for v in '123' if lo<=conf[v,r['id']]<hi];k=sum(r['v'+v]=='R' for r,v in q);print(f'   {lo} to {hi-1}:',share(k,len(q)))
    print('STRENGTH (sum of the confidences of the agreeing viewers / 3) of agreed subjects')
    for lo,hi in((0,25),(25,50),(50,75),(75,101)):
        s=[r for r in A if lo<=agreed(r)[3]<hi];k=sum(agreed(r)[2] for r in s);n=len(s);print(f'   {lo} to {hi-1}:',share(k,n),f'estimate {(k+.5)/(n+1):.2f}, 90% interval {beta.ppf(.05,k+.5,n-k+.5):.2f} to {beta.ppf(.95,k+.5,n-k+.5):.2f}')
    print('WITHOUT A SUBJECT:',', '.join(f"{r['id']}: {agreed(r)[0]} ({agreed(r)[1]}, strength {agreed(r)[3]:.0f})" for r in J if r['id'].startswith('none')))
