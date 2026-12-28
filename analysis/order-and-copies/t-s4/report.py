"""report.py : the runs against CHECKS.txt. Run in the folder t-s4. No graphics card. work/straighten4/all: the layouts that straighten4 writes to S2_TMP/all"""
import csv,glob,numpy as np, new
src=open('./analysis/straighten2/season.py').read(); OFF=[o for o in range(-12,13) if abs(o)>=6]; exec(src[src.index('def pairs('):src.index('def bits(')])
OLD='work/straighten4/all/'; S4='./analysis/straighten4/'
def other_p(z): return new.score(z['x'].astype(float),z['pos'].astype(int),92,z['hid'])
def other_n(z): i,u,v=pairs(z['x'],z['pos'].astype(int),92,z['hid']); return 1-u.sum()/v.sum()
def count(z): return len(pairs(z['x'],z['pos'].astype(int),92,z['hid'])[0])
P={};N={}     # copy -> own score, shape, empty, other score, pairs compared
def readp(cap):
    o={}
    for f in glob.glob(f'p-{cap}-*.tsv'):
        for l in open(f): k,h,s,q,e,_=l.split('\t'); z=np.load(f'p{cap}/{k}-{h}.npz'); o[k,int(h)]=(float(s),float(q),int(e),other_n(z),count(z))
    return o
P=readp(1199)
for l in open('n.tsv'): k,c,s,q,e,_=l.split('\t'); z=np.load(f'n/{k}.npz'); N[k]=(float(s),float(q),int(e),other_p(z),count(z))
sh={(r['kind'],r['seed']):float(r['shape']) for r in csv.DictReader(open(S4+'shapes.tsv'),delimiter='\t') if r['case']=='4' and r['fold']=='0'}
for r in csv.DictReader(open(S4+'runs.tsv'),delimiter='\t'):
    if r['case']=='4' and r['kind']!='true': z=np.load(OLD+f"4-92-{r['kind']}-{r['seed']}-{r['choice']}-0.npz"); N[f"CN-{r['kind']}-{r['seed']}"]=(float(r['score']),sh[r['kind'],r['seed']],int(r['empty']),other_p(z),count(z))
def show(title,g,t,cs):
    keys=[k for k in g if k.startswith(cs)]; print(f'{title}: {len(keys)} copies. true: row {t[0]:.3f}, shape {t[1]:.3f}, empty {t[2]}, other score {t[3]:.3f}, pairs compared {t[4]}')
    for kd in ('turned','pieces','moved'):
        v=np.array([g[k] for k in keys if '-'+kd+'-' in k])
        if len(v): print(f'   {kd:7} row mean {v[:,0].mean():.3f} highest {v[:,0].max():.3f} as high {(v[:,0]>=t[0]).sum()} | shape mean {v[:,1].mean():.3f} highest {v[:,1].max():.3f} as high {(v[:,1]>=t[1]).sum()} | empty mean {v[:,2].mean():.0f} most {v[:,2].max():.0f} | other score highest {v[:,3].max():.3f} | pairs mean {v[:,4].mean():.0f}')
    b=max(keys,key=lambda k:g[k][0]); l=t[0]-g[b][0]; print(f'   ROW LEAD {l:+.4f} (best {b}); shape lead {t[1]-max(g[k][1] for k in keys if "turned" in k):+.4f}; lead by the other score {t[3]-max(g[k][3] for k in keys):+.4f}; near the cap (1150+): {sum(1150<=g[k][2]<=1199 for k in keys)}'); return l
PP={k:v for (k,h),v in P.items() if h==2}; tp=PP['true']; tn=N['true']
show('P on CP',PP,tp,'CP'); a=show('P on CN',PP,tp,'CN'); b=show('N on CP',N,tn,'CP'); show('N on CN',N,tn,'CN')
print('VERDICT:','THE COPIES EXPLAIN IT' if a<=-.02 and b>=.02 else 'THE PROGRAM EXPLAINS IT' if a>=.02 and b<=-.02 else 'UNDECIDED',f'(P on CN {a:+.4f}, N on CP {b:+.4f})')
print('P, true order, fifths 0 to 4:',' '.join('%.3f'%P['true',h][0] for h in range(5)))
rk=lambda v:np.argsort(np.argsort(v))
for c in ('CN','CP'): K=[k for k in N if k.startswith(c)]; print('rank correlation of P and N over',c,len(K),'%.2f'%np.corrcoef(rk([PP[k][0] for k in K]),rk([N[k][0] for k in K]))[0,1])
if glob.glob('p-3600-*.tsv'): Q={k:v for (k,h),v in readp(3600).items()}; show('P with a cap of 3,600 on CN',Q,Q['true'],'CN')
