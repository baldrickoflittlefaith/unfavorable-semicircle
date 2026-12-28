"""report.py : the runs against the marks of CHECKS.txt. No graphics card. From the project folder; S2_TMP: scratch folder of the runs (new layouts in all/), S4_TMP: that of analysis/straighten4. Writes best.tsv, prints the report"""
import csv,os,numpy as np
T=[os.environ['S2_TMP']+'/all/',os.environ['S4_TMP']+'/all/']; H='analysis/free-width'; s=open('analysis/straighten4/lib4.py').read(); N=1800; BLUR=np.exp(-.5*(np.arange(-12,13)/4.)**2); exec(s[s.index('def shape'):s.index('def one4')])
WS=[76,84,92,100,108,116,124,132]; R={}
for f in ('analysis/straighten4/runs.tsv',H+'/runs.tsv'):
    for r in csv.DictReader(open(f),delimiter='\t'):
        if int(r['fold'])==0 and int(r['width']) in WS: R.setdefault((r['case'],r['kind'],int(r['seed'])),{})[int(r['width'])]=(float(r['score']),r['choice'])
def shp(k,W):
    n=f"{k[0]}-{W}-{k[1]}-{k[2]}-{R[k][W][1]}-0.npz"; z=np.load(next(t+n for t in T if os.path.exists(t+n))); return shape(z['x'],z['pos'].astype(int),W,z['hid'])
out=open(H+'/best.tsv','w'); out.write('case\tkind\tseed\tbest_width\tbest_score\tshapes_at_best\t'+'\t'.join(f'score_{w}' for w in WS)+'\n'); B={}
for k,v in R.items():
    if k[0]=='4' or k[0].startswith('k') or len(v)<8: continue
    m=max(WS,key=lambda w:v[w][0]); B[k]=(v[m][0],m,shp(k,m),v[100][0]); out.write('\t'.join(map(str,k))+f'\t{m}\t{v[m][0]:.4f}\t{B[k][2]:.4f}\t'+'\t'.join(f'{v[w][0]:.4f}' for w in WS)+'\n')
out.close()
for S in ('5','16','7b'):
    t=B.get((S,'true',0)); C={k:v for k,v in B.items() if k[0]==S and k[1]!='true'}
    if not t: continue
    print(f'SEASON {S}: best {t[0]:.3f} at {t[1]}, shapes there {t[2]:.3f}; at 100 {t[3]:.3f} | by width '+' '.join(f'{w}:{R[(S,"true",0)][w][0]:.3f}' for w in WS))
    for kd in ('turned','pieces','moved'):
        c=[v for k,v in C.items() if k[1]==kd]
        if c: a=np.array([v[0] for v in c]); q=np.array([v[2] for v in c]); o=np.array([v[3] for v in c]); print(f'  {kd}: {len(c)}: best of eight mean {a.mean():.3f}, highest {a.max():.3f} (at 100: {o.mean():.3f}, {o.max():.3f}; mean gain {(a-o).mean():+.3f}); as high as the season {(a>=t[0]).sum()} | shapes mean {q.mean():.3f}, highest {q.max():.3f}, as high {(q>=t[2]).sum()}')
    if len(C)<36: print(f'  only {len(C)} of 36 copies: no verdict'); continue
    h=max(v[0] for v in C.values()); u=max(v[2] for k,v in C.items() if k[1]=='turned'); m1,m2=t[0]>h,t[2]>u
    print(f"  MARK 1 {'met' if m1 else 'MISSED'} ({t[0]:.3f} against {h:.3f}, lead {t[0]-h:+.3f}; at 100 alone the lead was {t[3]-max(v[3] for v in C.values()):+.3f}); 1b, season at 100 against free copies: {'above' if t[3]>h else 'NOT above'}, {sum(v[0]>=t[3] for v in C.values())} of 36 as high; MARK 2 {'met' if m2 else 'MISSED'} ({t[2]:.3f} against {u:.3f})")
    q=[B[(f'{S}-slow{k}','true',0)] for k in range(1,5) if (f'{S}-slow{k}','true',0) in B]; p=[B[(f'{S}-known{k}','true',0)] for k in range(1,5) if (f'{S}-known{k}','true',0) in B]
    print('  slow lists, best of eight:',' '.join(f'{v[0]:.3f}@{v[1]}' for v in q),f'; as high as the season {sum(v[0]>=t[0] for v in q)} of {len(q)}')
    print('  known pictures, best of eight:',' '.join(f'{v[0]:.3f}@{v[1]}' for v in p),f'; above all 36 copies {sum(v[0]>h for v in p)} of {len(p)}; best width 92 to 108 in {sum(92<=v[1]<=108 for v in p)}')
    print(f'  later addition: known pictures whose shapes are above all 20 turned copies: {sum(v[2]>u for v in p)} of {len(p)}')
    if len(q)==4 and len(p)==4: print('  VERDICT:','DOES NOT SURVIVE' if not m1 else 'SURVIVES' if m2 and all(v[0]<t[0] for v in q) else 'UNDECIDED','' if m1 or sum(v[0]>h for v in p)>2 else '(weak test: fewer than 3 of 4 known pictures pass)')
