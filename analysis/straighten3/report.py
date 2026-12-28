"""report.py [all] : the table of runs against the marks of CHECKS.txt. No graphics card, nothing chosen here. Copies are judged on the folds the marks name (seasons 3 and 9: folds 0 and 1); with 'all' on every fold run (the repetition added on 25 December)"""
import csv,sys,numpy as np; from collections import defaultdict
R=list(csv.DictReader(open('analysis/straighten3/runs.tsv'),delimiter='\t')); G=defaultdict(list)
ALL=len(sys.argv)>1
R=[r for r in R if ALL or r['kind']=='true' or int(r['fold'])<2]
for r in R: G[(r['case'],int(r['width']),r['kind'],int(r['seed']),int(r['choice']))].append(r)
def sc(l): return 1-sum(float(r['apart_above']) for r in l)/sum(float(r['apart_beside']) for r in l)
W={'3':26,'9':79,'10':100,'11':14,'1':28,'17':100}; K=('pieces','turned','moved','shuffled')
for S,w in W.items():
    T=[(k[4],sc(v),len(v),[float(r['score']) for r in v]) for k,v in G.items() if k[0]==S and k[1]==w and k[2]=='true']
    if not T: continue
    t=np.mean([a[1] for a in T]); print(f'SEASON {S}, {w} wide. True order {t:.3f}: '+'; '.join(f'choice {a[0]}: {a[1]:.3f} ({a[2]} folds, {min(a[3]):.3f} to {max(a[3]):.3f})' for a in T)); C=[]
    for q in K:
        v=[(sc(l),k[3],len(l)) for k,l in G.items() if k[0]==S and k[1]==w and k[2]==q]
        if v: s=np.array([a[0] for a in v]); C+=list(s); print(f'  {q}: {len(s)} copies, {min(a[2] for a in v)} to {max(a[2] for a in v)} folds; mean {s.mean():.3f}, spread {s.std(ddof=1) if len(s)>1 else 0:.3f}, highest {s.max():.3f}; at or above the true order: {(s>=t).sum()}; empty places {np.mean([float(r["empty"]) for k,l in G.items() if k[0]==S and k[1]==w and k[2]==q for r in l]):.0f}')
    if C: print(f'  ALL {len(C)} copies: {(np.array(C)>=t).sum()} at or above; highest {max(C):.3f}: mark 1 {"PASSED" if t>max(C) else "FAILED"}. Empty places in the true order {np.mean([float(r["empty"]) for k,l in G.items() if k[0]==S and k[1]==w and k[2]=="true" for r in l]):.0f}')
    for k,l in sorted(G.items()):
        if k[0]==S and k[1]!=w and k[2]=='true': print(f'  other width {k[1]}: {sc(l):.3f} ({len(l)} folds)'+(f', above every copy: {sc(l)>max(C)}' if C else ''))
    P=[(k[0],sc(l)) for k,l in G.items() if k[0].startswith(f'k{S}-') and k[2]=='true']
    if P: v=np.array([a[1] for a in P]); print(f'  known pictures in its colours, true order: {len(v)}: '+' '.join('%.3f'%a for a in sorted(v))+(f'; above every copy of the season (power): {(v>max(C)).sum()} of {len(v)}; as high as the season: {(v>=t).sum()}' if C else ''))
    q=[(k[2],sc(l),k[0]) for k,l in G.items() if k[0].startswith(f'k{S}-') and k[2]!='true']
    if q: print('  copies of the known pictures: '+'; '.join(f'{kd} mean {np.mean([a[1] for a in q if a[0]==kd]):.3f}, highest {max(a[1] for a in q if a[0]==kd):.3f} ({sum(a[0]==kd for a in q)})' for kd in K if any(a[0]==kd for a in q)))
for S in ('3','9','10'):
    P=[sc(l) for k,l in G.items() if k[0].startswith(f'k{S}-') and k[2]=='true']
    if P and not any(k[0]==S for k in G): print(f'known pictures in season {S} colours:',' '.join('%.3f'%a for a in sorted(P)))
