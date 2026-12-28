"""starts.py : the 32 runs with new random starts against the marks of CHECKS.txt (change of plan, A and B), and the known pictures (C). Copies the layouts to layouts/. From the project folder, no graphics card"""
import glob,itertools,os,sys,numpy as np
H='analysis/season-17-width'; L='work/season-17-width/all'; WS=range(60,161,4); R={}
for f in glob.glob(H+'/runs-2*.tsv'):
    for l in open(f):
        v=l.split('\t')
        if v[0]!='list': R[v[0],int(v[1])]=(float(v[2]),float(v[3]),int(v[4]))
G={}
for (n,W),v in R.items():
    if '@' in n: b,s=n.split('@'); G.setdefault((b,W),{})[int(s)]=v
K=sorted(G,key=lambda k:k[0]!='true'); assert len(K)==4 and all(len(G[k])==8 for k in K),{k:len(v) for k,v in G.items()}
best=lambda p,j=0:[max((R[n,W] for W in WS)) [j] for n in sorted({n for n,_ in R if n.split('-')[0] in p}) if '@' not in n]
def gaps(p): return np.diff(p)>1
def near(g): return np.convolve(g,np.ones(5),'same')>0
def spots(a,b): return (near(b)[a].mean()+near(a)[b].mean())/2
def above(p,W): at=np.full(p.max()+1,-1); at[p]=np.arange(len(p)); return np.where(p>=W,at[np.clip(p-W,0,None)],-1)
os.makedirs(H+'/layouts',exist_ok=True); M={}; rng=np.random.default_rng(17)
print('A. NEW STARTS (8 each; judged by these runs only)')
for n,W in K:
    a=np.array([G[n,W][s] for s in sorted(G[n,W])]); M[n]=a
    print(f'{n} at {W}: score mean {a[:,0].mean():.3f}, spread {a[:,0].std(ddof=1):.3f}, lowest {a[:,0].min():.3f}, highest {a[:,0].max():.3f}; shapes mean {a[:,1].mean():.3f}; empty {a[:,2].min():.0f} to {a[:,2].max():.0f}; the run that chose it {R[n,W][0]:.3f}\n   scores',' '.join(f'{v:.3f}' for v in a[:,0]))
t=M['true']; hold=True
for n,W in K[1:]:
    d=t[:,0].mean()-M[n][:,0].mean(); e=np.sqrt(t[:,0].var(ddof=1)/8+M[n][:,0].var(ddof=1)/8); hold&=d>2*e; print(f'season less {n}: {d:+.3f}, standard error {e:.3f}, {d/e:+.1f} standard errors')
sl=max(best(('slow','cycle'))); tu=max(best(('turned',),1)); pic=hold and t[:,0].mean()>sl and t[:,1].mean()>tu
print(f'highest slow list {sl:.3f}; highest shapes of a turned copy {tu:.3f}\nRESULT:','the lead holds' if hold else 'the lead does not hold','; counts toward a picture:','yes' if pic else 'no')
print('\nB. GAPS FROM RUN TO RUN (28 pairs a list)')
for n,W in K:
    P=[]
    for s in range(90001,90009): z=np.load(f'{L}/{n}@{s}-{W}.npz'); P.append(z['pos'].astype(int)); np.savez_compressed(f'{H}/layouts/{n}-width-{W}-start-{s}.npz',**{k:z[k] for k in z.files})
    g=[gaps(p) for p in P]; A=[above(p,W) for p in P]; q=[];c=[];r=[]
    for i,j in itertools.combinations(range(8),2):
        q.append(spots(g[i],g[j])); c.append(np.mean([spots(g[i],np.roll(g[j],k)) for k in rng.integers(100,len(g[j])-100,200)])); m=(A[i]>=0)&(A[j]>=0); r.append((A[i]==A[j])[m].mean())
    word='the same places' if np.mean(r)>=.5 else 'partly' if all(a>b for a,b in zip(q,c)) else 'not the same places'
    print(f'{n} at {W}: gap spots a run {np.mean([v.sum() for v in g]):.0f}; within 2 videos {np.mean(q):.3f} (by chance {np.mean(c):.3f}), above chance in {sum(a>b for a,b in zip(q,c))} of 28 pairs; same video above {np.mean(r):.3f} (lowest {min(r):.3f}, highest {max(r):.3f}): {word}')
T={12:84,13:84,14:95,15:95,16:108,17:108,18:120,19:120}; h=max(best(('turned','pieces','moved'))); print(f'\nC. KNOWN PICTURES at their true width; highest best score of a copy {h:.3f}')
for l in (10,25,40):
    q=[(k,W,R.get((f't{k}-{l}',W))) for k,W in T.items()]; d=[v for v in q if v[2]]; print(f'{l}% lost: {sum(v[2][0]>h for v in d)} of {len(d)} above all copies;',', '.join(f't{k} at {W} {v[0]:.3f}' for k,W,v in d))
for n in ('t13-25','t14-25','t17-25','t19-10'):
    if all((n,W) in R for W in WS): m=max(WS,key=lambda W:R[n,W][0]); print(f'{n}: true {T[int(n[1:3])]}, best of 26 widths {m} ({R[n,m][0]:.3f})')
    else: print(n,'26 widths not complete')
