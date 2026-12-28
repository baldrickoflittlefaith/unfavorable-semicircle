"""next.py : once the verdict's 26 widths are done: takes the season and its three closest rivals at their best widths from the runs, and puts their 8 new starts at the head of the queue, the season's widths within 3 of its best at the end (CHECKS.txt, change of plan, A and D). From the project folder"""
import glob,os
WS=range(60,161,4); R={}
for f in glob.glob('analysis/season-17-width/runs-2*.tsv'):
    for l in open(f):
        v=l.split('\t')
        if v[0]!='list' and '@' not in v[0] and int(v[1]) in WS: R.setdefault(v[0],{})[int(v[1])]=float(v[2])
B={n:max((d[w],w) for w in WS) for n,d in R.items() if n=='true' or n.split('-')[0] in ('turned','pieces','moved') if all(w in d for w in WS)}; assert len(B)==37
r=sorted((n for n in B if n!='true'),key=lambda n:-B[n][0])[:3]; g=['true']+r
for n in g: print(n,'best width',B[n][1],'score',B[n][0])
Q='work/season-17-width/queue.txt'; q=[l.strip() for l in open(Q) if l.strip()]; W=B['true'][1]
q=[f'{n}@{s}:{B[n][1]}' for s in range(90001,90009) for n in g]+[s for s in q if '@' not in s]+[f'true:{W+d}' for d in (-3,-2,-1,1,2,3)]
open(Q+'.tmp','w').write('\n'.join(q)+'\n'); os.replace(Q+'.tmp',Q)
