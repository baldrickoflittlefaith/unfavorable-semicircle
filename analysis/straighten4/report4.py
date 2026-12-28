"""report4.py : the runs against the marks of CHECKS.txt. No graphics card. S2_TMP: the scratch folder of the runs (layouts in all/). Writes shapes.tsv, prints the report"""
import csv,os,sys,types,numpy as np
H='analysis/straighten4'; T=os.environ['S2_TMP']+'/all/'; s=open(H+'/lib4.py').read(); N=1800; BLUR=np.exp(-.5*(np.arange(-12,13)/4.)**2); exec(s[s.index('def shape'):s.index('def one4')])
R=[{**r,'width':int(r['width']),'seed':int(r['seed']),'fold':int(r['fold']),'score':float(r['score']),'empty':int(r['empty'])} for r in csv.DictReader(open(H+'/runs.tsv'),delimiter='\t')]
with open(H+'/shapes.tsv','w') as f:
    f.write('case\twidth\tkind\tseed\tfold\tshape\n')
    for r in R: z=np.load(T+f"{r['case']}-{r['width']}-{r['kind']}-{r['seed']}-{r['choice']}-{r['fold']}.npz"); r['shape']=shape(z['x'],z['pos'].astype(int),r['width'],z['hid']); f.write(f"{r['case']}\t{r['width']}\t{r['kind']}\t{r['seed']}\t{r['fold']}\t{r['shape']:.4f}\n")
W={'17':100,'7b':100,'4':92,'5':100,'16':100}; g=lambda S,k,w:[r for r in R if r['case']==S and r['kind']==k and r['width']==w and r['fold']==0]
print('KNOWN PICTURES (true order | two turned copies): score; shapes')
for k in range(1,6):
    t,c=g(f'k17-{k}','true',100),g(f'k17-{k}','turned',100)
    if t and c: t=t[0]; print(f"  t{k:02d}: {t['score']:.3f} | "+' '.join('%.3f'%r['score'] for r in c)+f"; {t['shape']:.3f} | "+' '.join('%.3f'%r['shape'] for r in c)+f"; above both: score {t['score']>max(r['score'] for r in c)}, shapes {t['shape']>max(r['shape'] for r in c)}")
for S,w in W.items():
    t=g(S,'true',w)
    if not t: continue
    t=t[0]; print(f"SEASON {S}, {w} wide: true order: score {t['score']:.3f}, shapes {t['shape']:.3f}, empty {t['empty']}"); C=[]
    for k in ('turned','pieces','moved'):
        c=g(S,k,w); C+=c
        if c: v=np.array([r['score'] for r in c]); q=np.array([r['shape'] for r in c]); print(f"  {k}: {len(c)} copies: score mean {v.mean():.3f}, spread {v.std(ddof=1) if len(v)>1 else 0:.3f}, highest {v.max():.3f}, as high as the true order {(v>=t['score']).sum()} | shapes mean {q.mean():.3f}, highest {q.max():.3f}, as high {(q>=t['shape']).sum()} | empty {np.mean([r['empty'] for r in c]):.0f}")
    if C:
        m=max(r['score'] for r in C); u=max(r['shape'] for r in C if r['kind']=='turned'); print(f"  {len(C)} copies: MARK 1 {'passed' if t['score']>m else 'FAILED'} (highest {m:.3f}); SIGN 2 {'passed' if t['shape']>u else 'FAILED'} (highest turned {u:.3f})")
    o=[r for r in R if r['case']==S and r['kind']=='true' and r['width']==w]
    if len(o)>1: print('  true order, all fifths run:',' '.join('%.3f'%r['score'] for r in o),'| shapes',' '.join('%.3f'%r['shape'] for r in o))
if os.path.exists(H+'/widths.tsv'):
    B=[l.rstrip('\n').split('\t') for l in open(H+'/widths.tsv')]; best=[]; up=[]
    print('WIDTHS, season 17: chosen width: score at 100 -> score at the chosen width')
    for S,k,sd,m,_ in B:
        a=[r for r in g(S,k,100) if r['seed']==int(sd)]; b=[r for r in g(S,k,int(m)) if r['seed']==int(sd)]
        if a and b:
            a,b=a[0]['score'],b[0]['score']; print(f'  {k} {sd}: {m}: {a:.3f} -> {b:.3f}')
            if k!='true': best.append(max(a,b)); up.append(b-a)
    if best: t=g('17','true',100)[0]['score']; print(f"  {len(best)} turned copies: mean change {np.mean(up):+.3f}; mean of the better {np.mean(best):.3f}, highest {max(best):.3f}; true order at 100 {t:.3f}: {'passed' if t>max(best) else 'FAILED'}")
